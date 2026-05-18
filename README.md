# emoji‑mapper

**emoji‑mapper** is a minimalist command‑line utility written in Python that replaces a set of predefined keywords with their corresponding emojis.

### Features
- Zero‑dependency, runs with Python 3.8+.
- Simple keyword → emoji dictionary that can be extended.
- Reads from stdin or a file and prints the transformed text to stdout.

### Installation
```bash
# Clone the repo
git clone https://github.com/your‑username/emoji‑mapper.git
cd emoji‑mapper
# (Optional) create a virtual environment
python -m venv .venv && source .venv/bin/activate
# Run the script directly
python emoji_mapper.py "I love coffee and cats"
```

### Usage
```bash
# Pipe text
echo "I love pizza and coffee" | python emoji_mapper.py

# Pass a file
python emoji_mapper.py -f notes.txt
```

### Extending the dictionary
Edit the `EMOJI_DICT` variable in `emoji_mapper.py` to add or change mappings.

### License
MIT – see the repo for details.
