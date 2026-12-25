"""Measure facial Action Units in videos and plot how they change over time.

Usage: python analyze.py [video_folder] [output_folder]
"""
import re
import sys
from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import pandas as pd
import torch
from feat import Detectorv2

VIDEO_TYPES = {".mp4", ".mkv", ".mov"}


def video_info(path):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    cap.release()
    return fps, frames


def analyse(table, total_frames):
    """Return summary scores and the activation curve for one video."""
    cols = [c for c in table.columns if re.fullmatch(r"AU\d\d", c)]
    faces = table.dropna(subset=cols)
    if faces.empty:
        return None, None
    activation = faces[cols].mean(axis=1).groupby(faces["frame"]).mean()
    position = activation.index / total_frames
    scores = {
        "richness": (faces[cols] > 0.5).sum(axis=1).mean(),
        "activation": faces[cols].mean(axis=1).mean(),
        "face_rate": faces["frame"].nunique() / table["frame"].nunique(),
        "opening": activation[position < 1 / 3].mean(),
        "middle": activation[(position >= 1 / 3) & (position < 2 / 3)].mean(),
        "ending": activation[position >= 2 / 3].mean(),
    }
    return scores, (position, activation.rolling(5, min_periods=1).mean())


def main():
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "videos")
    output = Path(sys.argv[2] if len(sys.argv) > 2 else "results")
    videos = sorted(p for p in source.glob("*") if p.suffix.lower() in VIDEO_TYPES)
    if not videos:
        sys.exit(f"No videos found in '{source}'")
    output.mkdir(parents=True, exist_ok=True)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("Using:", device)
    detector = Detectorv2(device=device)
    detector.multitask.amp = False  # avoids a bfloat16 error on some GPUs

    rows, curves = [], {}
    for video in videos:
        fps, total = video_info(video)
        if fps <= 0 or total <= 0:
            print("Skipped (cannot read):", video.name)
            continue
        saved = output / f"{video.stem}_aus.csv"
        if not saved.exists():  # delete the CSV to analyse a video again
            result = detector.detect(str(video), data_type="video", skip_frames=round(fps))
            result.to_csv(saved, index=False)
        scores, curve = analyse(pd.read_csv(saved), total)
        if scores is None:
            print("No faces found:", video.name)
            continue
        rows.append({"video": video.name, **scores})
        curves[video.stem] = curve

    if not rows:
        sys.exit("No results to summarise")
    summary = pd.DataFrame(rows)
    summary.to_csv(output / "summary.csv", index=False)
    print(summary.round(2).to_string(index=False))

    fig, axes = plt.subplots(len(curves), 1, figsize=(10, 2 * len(curves) + 1),
                             sharex=True, sharey=True, squeeze=False)
    for ax, (name, (x, y)) in zip(axes[:, 0], curves.items()):
        ax.plot(x, y)
        ax.set_title(name)
    axes[-1, 0].set_xlabel("Position in video (0 = start, 1 = end)")
    fig.supylabel("AU activation (5-frame average)")
    plt.tight_layout()
    plt.savefig(output / "timeline.png", dpi=150)


if __name__ == "__main__":
    main()
