# Pilot results: facial expressions in short drama episodes

## What was analysed

- 7 episodes (about 19 minutes) from the first part of one short drama
- One frame per second, analysed with Py-Feat for 20 facial Action Units (AUs)

## Measures

- **Richness:** average number of AUs above 0.5 per detected face
- **Activation:** average AU value (not a direct measure of emotional intensity)
- **Face rate:** share of sampled frames with a detected face
- **Opening, middle, ending:** activation in each third of an episode

## Results

| Episode | Richness | Activation | Face rate | Opening | Middle | Ending |
|---|---|---|---|---|---|---|
| 1 | 3.91 | 0.25 | 0.87 | 0.29 | 0.27 | 0.24 |
| 2 | 3.68 | 0.24 | 0.90 | 0.25 | 0.25 | 0.23 |
| 3 | 3.00 | 0.21 | 0.88 | 0.25 | 0.23 | 0.26 |
| 4 | 3.44 | 0.22 | 0.88 | 0.26 | 0.27 | 0.21 |
| 5 | 3.13 | 0.22 | 0.90 | 0.24 | 0.24 | 0.23 |
| 6 | 3.65 | 0.25 | 0.90 | 0.29 | 0.26 | 0.24 |
| 7 | 3.53 | 0.24 | 0.95 | 0.28 | 0.23 | 0.24 |
| **Mean** | **3.48** | **0.23** | **0.90** | **0.27** | **0.25** | **0.24** |

![Activation over each episode](timeline_samples.png)

On average, activation was higher in the opening third than in the ending third. The ending was lower than the opening in 6 of the 7 episodes.

## Limitations

- All episodes come from one drama, so the results may not apply to others.
- No significance tests were run.
- The link between expressions and popularity was not tested.
- Automated AU detection can be wrong with poor lighting, side views or covered faces.
- AU scores describe facial movements, not what a person really feels.

No videos or face images are included in this repository.
