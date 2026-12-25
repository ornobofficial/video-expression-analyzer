# Video Expression Analyzer

Measures facial movements (Action Units, or AUs) in videos and shows how they change over time.
It uses the pretrained models in [Py-Feat](https://py-feat.org).

## What it gives you

- **Richness:** average number of AUs above 0.5 per detected face
- **Activation:** average AU value
- **Face rate:** share of sampled frames with a detected face
- **Timeline:** activation from the start to the end of each video

One frame per second is analysed.

## Run

    pip install -r requirements.txt
    python analyze.py

Put your videos in a `videos` folder first. Output goes to `results`.

## Limitations

AU scores describe facial movements. They do not tell you what a person really feels.
Results can be wrong with poor lighting, side views or covered faces.
Use only videos you have permission to analyse, and check the licences of the Py-Feat models before commercial use.

## Planned

- A simple web page for uploading a video
- Emotion from speech or subtitles
