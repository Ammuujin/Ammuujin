# Amuujin Erdenesaikhan

I’m an AI master’s student in the **Stochastic Dynamics and Machine Learning (SDML) Lab at Korea University**, advised by Professor Anh Tong. I build retrieval systems and study how to check the evidence behind answers from language models.

[Portfolio](https://amuujin.dev/) · [LinkedIn](https://www.linkedin.com/in/amuujin/) · [Email](mailto:amuujine@gmail.com)

## Can a correct answer cite the wrong year?

In this [small Python example](https://github.com/Ammuujin/Ammuujin/tree/main/examples/filing-check), a company reports a 12.50% operating margin two years in a row. A model can give the right percentage for 2024 using only the 2023 figures. The checker scores the **value, unit and cited cells** separately so you can see exactly which check fails.

```sh
git clone https://github.com/Ammuujin/Ammuujin.git
cd Ammuujin/examples/filing-check
python3 check.py
python3 -m unittest -v
```

The example runs offline with Python 3.10 or later. Three of the four synthetic answers have the right number. Only one also has the right unit and citations.

[Scoring code](https://github.com/Ammuujin/Ammuujin/blob/main/examples/filing-check/check.py) · [Tests](https://github.com/Ammuujin/Ammuujin/blob/main/examples/filing-check/test_check.py) · [Try your own answer](https://github.com/Ammuujin/Ammuujin/tree/main/examples/filing-check#try-a-different-answer)

## Selected projects

**[Evaluating tool use on Korean financial statements](https://amuujin.dev/projects/dart-financial-statements)**  
I compared Gemini with and without table lookup and a calculator on 12 questions drawn from four Samsung Electronics and SK hynix filings. Both methods got all 12 answers and citations right. The pilot was too small to show an advantage for either method. You can compare each answer with the original rows.

**[K-Start](https://amuujin.dev/projects/profile-k-start) · Document retrieval**  
I led a team building an assistant for international students in Korea. I split university and government documents into passages, indexed them in a vector database and retrieved relevant passages for the model to use when answering questions.

**[TOPIKTOI](https://amuujin.dev/projects/profile-topiktoi) · Automated writing feedback**  
I built and launched a Korean exam preparation platform for Mongolian learners using React, TypeScript, Firebase and the Gemini API. Students can review a score breakdown, corrections and a sample answer after submitting an essay.

**[Forecasting EUR/USD volatility](https://amuujin.dev/projects/fx-volatility)**  
I compared GARCH, an exponentially weighted moving average and a rolling variance baseline using only data available before each forecast. Change the estimation window to see how the results vary.

## Background

I studied Software Engineering and Financial Engineering at Ajou University. I work mainly in Python and TypeScript, with experience in PyTorch, SQL, React, Node.js, Firebase, AWS and Docker.
