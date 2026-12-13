<div align="center">

<img src="assets/banner.png" alt="Natural Language Processing: video lectures, notes, notebooks and practice exam" width="100%">

<br>

![Course](https://img.shields.io/badge/Course-NLP%20·%207th%20Semester-182A4A?style=for-the-badge)
![Lectures](https://img.shields.io/badge/Video%20Lectures-5-E89128?style=for-the-badge)
![Runtime](https://img.shields.io/badge/Runtime-1h%2038m-182A4A?style=for-the-badge)
![Language](https://img.shields.io/badge/Narration-Hinglish-E89128?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=flat-square&logo=spacy&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-154F5B?style=flat-square)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

**Everything needed to understand the course and solve any scenario question in the exam:**<br>
narrated video lectures with real-world examples, theory notes, slides, spaCy notebooks and a practice paper.

[Video Lectures](#-video-lectures) · [Practice Exam](#-practice-exam) · [Study Material](#-study-material) · [Study Path](#-suggested-study-path) · [Getting Started](#-getting-started)

</div>

---

## 🎬 Video Lectures

Each lecture explains the concepts with everyday examples (WhatsApp messages, tweets, product reviews, news articles). It ends with a **worked exam scenario** and a **step-by-step method for solving any question** on that topic. Click a thumbnail to open the video.

<table>
<tr>
<td width="50%" valign="top">
<a href="Video%20Lectures/Lecture%201%20-%20Text%20Preprocessing%20(Hindi).mp4"><img src="assets/lecture1.jpg" alt="Lecture 1 title slide"></a>
<h3>01 · Text Preprocessing</h3>
⏱ 23 min · 15 slides<br>
The preprocessing pipeline, cleaning and normalizing messy text, regular expressions, and when removing stop words destroys meaning.
</td>
<td width="50%" valign="top">
<a href="Video%20Lectures/Lecture%202%20-%20Tokenization%20and%20Sentence%20Segmentation%20(Hindi).mp4"><img src="assets/lecture2.jpg" alt="Lecture 2 title slide"></a>
<h3>02 · Tokenization & Sentence Segmentation</h3>
⏱ 18 min · 12 slides<br>
spaCy vs NLTK, how spaCy splits text with prefix, suffix, infix and exception rules, and finding sentence boundaries.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="Video%20Lectures/Lecture%203%20-%20Stemming%20Lemmatization%20and%20Stop%20Words%20(Hindi).mp4"><img src="assets/lecture3.jpg" alt="Lecture 3 title slide"></a>
<h3>03 · Stemming, Lemmatization & Stop Words</h3>
⏱ 18 min · 14 slides<br>
Porter vs Snowball stemmers, lemmatization, choosing the right one for search engines and chatbots, and custom stop words.
</td>
<td width="50%" valign="top">
<a href="Video%20Lectures/Lecture%204%20-%20POS%20NER%20and%20Rule-Based%20Matching%20(Hindi).mp4"><img src="assets/lecture4.jpg" alt="Lecture 4 title slide"></a>
<h3>04 · POS, NER & Rule-Based Matching</h3>
⏱ 20 min · 15 slides<br>
Token attributes, POS tags, dependency parsing, named entities, noun chunks, displaCy, Matcher and PhraseMatcher.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="Video%20Lectures/Lecture%205%20-%20Text%20Classification%20and%20Metrics%20(Hindi).mp4"><img src="assets/lecture5.jpg" alt="Lecture 5 title slide"></a>
<h3>05 · Text Classification & Metrics</h3>
⏱ 19 min · 14 slides<br>
The ML process, the confusion matrix, accuracy, precision, recall and F1, and which metric to trust for spam filters vs disease screening.
</td>
<td width="50%" valign="top">
<h3>💡 How to use these videos</h3>

- Watch them in order: each lecture builds on the one before.
- Pause on the **worked scenario** slide and try it yourself first.
- The last slide of every lecture is a checklist for exam questions. Keep it handy.
- English versions of Lectures 1 and 2 are also in [`Video Lectures/`](Video%20Lectures/).

</td>
</tr>
</table>

> 🛠️ The videos are built from Python scripts. See the [video lectures README](Video%20Lectures/README.md) to rebuild or edit them.

---

## 📝 Practice Exam

<table>
<tr>
<td>

**[NLP_Scenario_Based_Exam_Paper.pdf](NLP_Scenario_Based_Exam_Paper.pdf)**

5 long scenario questions · 10 marks each · **50 marks** · **3 hours**

| Q | Scenario | Tests |
|:-:|----------|-------|
| 1 | Helpdesk chatbot | Preprocessing pipeline, regex |
| 2 | News summarizer | Tokenization, sentence segmentation |
| 3 | Search engine vs chatbot | Stemming vs lemmatization |
| 4 | News article analysis | POS, NER, rule-based matching |
| 5 | SMS spam filter & disease screener | Confusion matrix, precision, recall, F1 |

</td>
</tr>
</table>

---

## 📚 Study Material

| | File | What's inside |
|:-:|------|---------------|
| 📘 | [NLP_Theory_Notes.pdf](NLP_Theory_Notes.pdf) | Theory notes for the whole course |
| 📊 | [Week02_Text_Preprocessing.pdf](Week02_Text_Preprocessing.pdf) | Slides: text preprocessing |
| 📊 | [Week 3 Tax Preprocessig conti.pdf](Week%203%20Tax%20Preprocessig%20conti.pdf) | Slides: text preprocessing (continued) |
| 📊 | [04-Text Classification Part 1 (1).pdf](04-Text%20Classification%20Part%201%20(1).pdf) | Slides: text classification and evaluation metrics |
| 💻 | [05-Vocabulary-and-Matching.ipynb](05-Vocabulary-and-Matching.ipynb) | Notebook: spaCy Matcher and PhraseMatcher |
| 🗂️ | [Notebooks.zip](Notebooks.zip) | 10 spaCy notebooks (listed below) |

<details>
<summary><b>What's in Notebooks.zip</b></summary>
<br>

| Notebook | Topic |
|----------|-------|
| `000-Spacy-Basics` | Loading spaCy, the `nlp` pipeline, `Doc` and `Token` objects |
| `000-POS-Basics` | Part-of-speech tagging |
| `001-Visualizing-POS` | Dependency trees with displaCy |
| `002-NER-Named-Entity-Recognition` | Named entities and adding new ones |
| `003-Visualizing-NER` | Entity highlighting with displaCy |
| `01-Tokenization` | How spaCy splits text into tokens |
| `02-Stemming` | Porter and Snowball stemmers in NLTK |
| `03-Lemmatization` | Lemmas in spaCy |
| `04-Sentence-Segmentation` | Sentence boundaries and custom rules |
| `04-Stop-Words` | spaCy's stop word list, adding and removing words |

</details>

---

## 🧭 Suggested Study Path

```mermaid
flowchart LR
    A["📘 Read the<br>theory notes"] --> B["🎬 Watch<br>lectures 1–5"]
    B --> C["💻 Run the<br>notebooks"]
    C --> D["📝 Attempt the<br>practice exam"]
    D --> E["🔁 Rewatch the<br>worked scenarios"]
```

---

## 🚀 Getting Started

```bash
# 1. Get the repository
git clone https://github.com/b17br34k3r/NLP-LECTURES.git
cd NLP-LECTURES

# 2. Install the libraries used in the notebooks
pip install spacy nltk jupyter
python -m spacy download en_core_web_sm

# 3. Unzip and open the notebooks
unzip Notebooks.zip
jupyter notebook
```

> [!NOTE]
> One older notebook uses `spacy.load('en')`, which newer spaCy versions don't accept. Change it to `spacy.load('en_core_web_sm')`.

---

## 📁 Repository Structure

```
NLP-LECTURES/
├── 🎬 Video Lectures/
│   ├── Lecture 1 … Lecture 5 (Hindi).mp4
│   ├── README.md
│   └── src/                      # scripts that build the videos
├── 📝 NLP_Scenario_Based_Exam_Paper.pdf
├── 📘 NLP_Theory_Notes.pdf
├── 📊 Week02 / Week 3 / 04-Text Classification slides (PDF)
├── 💻 05-Vocabulary-and-Matching.ipynb
├── 🗂️ Notebooks.zip
└── 🖼️ assets/                    # banner and thumbnails for this README
```

<div align="center">
<br>

**Made for exam prep · Good luck! 🍀**

</div>
