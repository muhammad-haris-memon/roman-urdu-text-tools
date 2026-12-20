# Roman Urdu Text Tools

Small Python helpers by Muhammad Haris for working with Roman Urdu —
Urdu written in Latin script, the way it is typed in chats, captions and
file names every day.

- `slugify(text)` — URL/file-safe slug:
  `"Meri Kahani, Part 2!"` → `"meri-kahani-part-2"`
- `clean_text(text)` — collapse extra spaces and tidy punctuation spacing:
  `"yeh   ek  test hai , theek ?"` → `"yeh ek test hai, theek?"`
- `count_words(text)` / `count_chars(text)` — word and character counts.

## Usage

```bash
python3 roman_urdu_text_tools.py slug "Meri Kahani, Part 2!"
# meri-kahani-part-2

python3 roman_urdu_text_tools.py clean "yeh   ek  test hai , theek ?"
# yeh ek test hai, theek?

python3 roman_urdu_text_tools.py count "yeh ek test hai"
# words: 4
# characters (with spaces): 15
# characters (without spaces): 12
```

Or import it:

```python
from roman_urdu_text_tools import slugify, clean_text
slugify("Dil Ki Baat")   # "dil-ki-baat"
```

## Tests

```bash
python3 -m unittest discover -v
```

No dependencies beyond Python 3.10+ standard library.

## License

MIT — see `LICENSE`.
