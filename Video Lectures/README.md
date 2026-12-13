# NLP Video Lectures (Hinglish)

Narrated video lectures for a 7th-semester **Natural Language Processing** course. Each lecture explains the theory with real-world examples. It ends with a worked exam-style scenario and a step-by-step method for solving any scenario question on that topic.

- **Narration:** Hinglish (Hindi with English technical terms)
- **Slides:** English
- **Format:** MP4, 1280×720

## Lectures

| # | Lecture | Topics | Length |
|---|---------|---------|--------|
| 1 | [Text Preprocessing](Lecture%201%20-%20Text%20Preprocessing%20(Hindi).mp4) | Preprocessing pipeline, cleaning, normalization, regular expressions | 23 min |
| 2 | [Tokenization and Sentence Segmentation](Lecture%202%20-%20Tokenization%20and%20Sentence%20Segmentation%20(Hindi).mp4) | spaCy vs NLTK, prefix/suffix/infix/exception rules, sentence boundaries | 18 min |
| 3 | [Stemming, Lemmatization and Stop Words](Lecture%203%20-%20Stemming%20Lemmatization%20and%20Stop%20Words%20(Hindi).mp4) | Porter vs Snowball stemmers, lemmatization, when to use which, stop words | 18 min |
| 4 | [POS, NER and Rule-Based Matching](Lecture%204%20-%20POS%20NER%20and%20Rule-Based%20Matching%20(Hindi).mp4) | POS tags, named entities, noun chunks, displaCy, Matcher and PhraseMatcher | 20 min |
| 5 | [Text Classification and Metrics](Lecture%205%20-%20Text%20Classification%20and%20Metrics%20(Hindi).mp4) | ML process, confusion matrix, accuracy, precision, recall, F1 | 19 min |

English-narrated versions of Lectures 1 and 2 are also included (the files without "(Hindi)" in the name).

## How the videos are made

The `src/` folder holds the script that builds the videos.

| File | What it contains |
|------|------------------|
| `src/lectureN.py` | Slide content and English narration for lecture N |
| `src/lectureN_hi.py` | Hinglish narration for lecture N, one entry per slide |
| `src/build.py` | Draws the slides (Pillow), records narration (edge-tts) and joins everything into an MP4 (ffmpeg) |

### Rebuild a lecture

You need Python 3, [ffmpeg](https://ffmpeg.org/) on your PATH, and Windows (the script uses the Segoe UI and Consolas fonts from `C:/Windows/Fonts`). edge-tts needs an internet connection.

```bash
pip install pillow edge-tts
cd src
python build.py lecture1:hi      # Hinglish version of Lecture 1
python build.py lecture3         # English version of Lecture 3
python build.py lecture4:hi lecture5:hi   # several at once
```

Temporary files go to `src/_work/` and can be deleted. Audio that was already recorded is reused, so a build that was interrupted picks up where it stopped.
