# Tteokbokki

A journaling script in the style of *I Want to Die But I Want to Eat Tteokbokki*.

## Usage

```
python main.py
```

By default, the first speaker is called "Chị" and the second speaker is called "Em". This can easily be changed by modifying the list in `main.py`.

To make a new paragraph, simply press `Enter` twice to skip the next speaker.

Type `exit` to end the script, or just kill the program.

## Installation

If you would like an executable, you can use `pyinstaller`:

```
python -m venv .venv
pip install pyinstaller
pyinstaller main.py -F -n tteokbokki
```

If you would like an alias, you can add the following line to your `.bashrc`:

```
alias tteokbokki="cd /path/to/repo && dist/tteokbokki && cd ~-"
```
