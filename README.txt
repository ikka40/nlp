NLP Practicals 1–6
------------------

Set up on Windows
-----------------

Use Python 3.12, the version used to verify the sample outputs. Put the six
Python files in one folder. Open that folder in File Explorer, type cmd
in the address bar, and press Enter. You can also use a VS Code Command
Prompt terminal opened in that folder.

Create and activate a local Python environment, then install the packages
and download the NLTK data. Run each line separately.

   py -3.12 -m venv .venv
   .venv\Scripts\activate.bat
   python -m pip install "nltk>=3.9,<4" "scikit-learn>=1.5,<2"
   python -m nltk.downloader stopwords wordnet averaged_perceptron_tagger_eng

If the py launcher is unavailable and python --version shows Python 3.12,
use python -m venv .venv for the first line. On later visits, activate
.venv again before running the scripts. In VS Code, you can also select
.venv\Scripts\python.exe using Python: Select Interpreter.

If using Anaconda Prompt, activate your chosen Conda environment and run
the last two setup commands in it. Then go to the folder containing the scripts.

Packages, dictionaries, and folders
-----------------------------------

- nltk
  Practical 1 tokenization, stemming, part-of-speech tagging, and lemmatization.
- stopwords
  Practical 1 English stopword list.
- wordnet
  Practical 1 dictionary data for lemmatization.
- averaged_perceptron_tagger_eng
  Practical 1 English part-of-speech tagger.
- scikit-learn
  Practical 3 text classification, Practical 4 document retrieval, and Practical 5 clustering.
- re, collections, random
  Practical 2 or 6. These modules come with Python.

The NLTK downloader creates or uses an nltk_data folder. It places
stopwords and wordnet under corpora and the English tagger under
taggers. To see the folders NLTK searches, run
python -c "import nltk; print(nltk.data.path)".
Practicals 1–6 use typed text or examples already in the scripts.
Internet access is needed for setup. No separate dataset files are required.

Run the scripts
---------------

- 1. Text preprocessing
  python practical_01.py
  Type i want to go home.
- 2. Regular expressions
  python practical_02.py
  The version in the practical PDF runs its built-in order message. If you use the interactive version, type a message when prompted.
- 3. Text classification
  python practical_03.py
  Type today i will play cricket.
- 4. Document retrieval
  python practical_04.py
  Type India, or press Enter for the default query.
- 5. Document clustering
  python practical_05.py
  Runs automatically and prints both sets of clusters.
- 6. Bigram and trigram models
  python practical_06.py
  Runs automatically and prints probabilities, generated text, and unseen transition counts.

If your downloaded filename has a suffix, use its exact name in quotes,
for example python "practical_01(2).py", or rename the local file to
practical_01.py and use the command listed above.

Anaconda Jupyter Notebook
-------------------------

1. Open Anaconda Navigator, go to Home, and click Launch on Jupyter
   Notebook. Open the folder containing your six Python scripts and
   create a Python 3 notebook in the same folder.

2. Paste this line into the first cell and press Shift+Enter.

   %pip install "nltk>=3.9,<4" "scikit-learn>=1.5,<2"

3. In the next cell, run these lines to download the data for Practical 1.

   import nltk

   nltk.download("stopwords")
   nltk.download("wordnet")
   nltk.download("averaged_perceptron_tagger_eng")

4. Run each of these commands in its own notebook cell.

   %run practical_01.py
   %run practical_02.py
   %run practical_03.py
   %run practical_04.py
   %run practical_05.py
   %run practical_06.py

   Type your input below the cell when prompted, then press Enter.
   For Practical 1, try "i want to go home."

   If a filename includes a suffix, use its exact name in quotes.

   %run "practical_01(2).py"

   If Jupyter reports that the file is missing, check the notebook's
   current folder by running %pwd in a cell.

Google Colab
------------

Run this setup in the first code cell.

   %pip install -q "nltk>=3.9,<4" "scikit-learn>=1.5,<2"

   import nltk
   for resource in ("stopwords", "wordnet", "averaged_perceptron_tagger_eng"):
       nltk.download(resource, quiet=True)

Paste the code for the practical into the next cell and run it. When prompted,
type your answer below the cell. Repeat setup if you start a fresh runtime.

See SAMPLE_OUTPUT.txt for a reference run of all six scripts.
