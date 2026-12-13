# NLP Lectures (7th Semester)

Study material for a 7th-semester **Natural Language Processing** course: course notes and slides, spaCy notebooks, a scenario-based practice exam, and narrated video lectures in Hinglish.

## Contents

| Item | What it is |
|------|------------|
| [Video Lectures/](Video%20Lectures/) | 5 narrated video lectures in Hinglish (about 1 hr 38 min in total), with real-world examples and a worked exam scenario at the end of each. See the [video lectures README](Video%20Lectures/README.md) |
| [NLP_Scenario_Based_Exam_Paper.pdf](NLP_Scenario_Based_Exam_Paper.pdf) | Practice paper: 5 long scenario questions, 10 marks each (50 marks, 3 hours) |
| [NLP_Theory_Notes.pdf](NLP_Theory_Notes.pdf) | Theory notes for the course |
| [Week02_Text_Preprocessing.pdf](Week02_Text_Preprocessing.pdf) | Slides: text preprocessing |
| [Week 3 Tax Preprocessig conti.pdf](Week%203%20Tax%20Preprocessig%20conti.pdf) | Slides: text preprocessing (continued) |
| [04-Text Classification Part 1 (1).pdf](04-Text%20Classification%20Part%201%20(1).pdf) | Slides: text classification and evaluation metrics |
| [05-Vocabulary-and-Matching.ipynb](05-Vocabulary-and-Matching.ipynb) | Notebook: spaCy Matcher and PhraseMatcher |
| [Notebooks.zip](Notebooks.zip) | spaCy notebooks: basics, tokenization, stemming, lemmatization, stop words, sentence segmentation, POS tagging, NER and displaCy visualization |

## Topics covered

1. **Text preprocessing:** the cleaning and normalization pipeline, and regular expressions
2. **Tokenization and sentence segmentation:** spaCy vs NLTK, and prefix, suffix, infix and exception rules
3. **Stemming, lemmatization and stop words:** Porter vs Snowball, and when to use which
4. **POS tagging, NER and rule-based matching:** noun chunks, displaCy, Matcher and PhraseMatcher
5. **Text classification:** the ML process, the confusion matrix, and accuracy, precision, recall and F1

## Video lectures

| # | Lecture | Length |
|---|---------|--------|
| 1 | Text Preprocessing | 23 min |
| 2 | Tokenization and Sentence Segmentation | 18 min |
| 3 | Stemming, Lemmatization and Stop Words | 18 min |
| 4 | POS, NER and Rule-Based Matching | 20 min |
| 5 | Text Classification and Metrics | 19 min |

## Running the notebooks

```bash
pip install spacy nltk jupyter
python -m spacy download en_core_web_sm
jupyter notebook
```
