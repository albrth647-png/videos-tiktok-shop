#!/usr/bin/env python3
"""Replace the /*WORDS*/[] placeholder in video.html with real word timings."""
import json
import re
import sys

html_path = sys.argv[1]
json_path = sys.argv[2]

words = json.load(open(json_path))
text = open(html_path).read()
replacement = json.dumps(words, ensure_ascii=False)
text = text.replace("const WORDS = /*WORDS*/[];", "const WORDS = " + replacement + ";")
open(html_path, "w").write(text)
print("injected", len(words), "words")
