import os

# Cat's Out-of-Office: one auto-reply line, gate cap 200 characters.
line = (
    "AUTO-REPLY: My human is on vacation and left me in charge; "
    "I have reviewed your email from the sunny spot and decided "
    "it can wait until after my third nap."
)


def check(text):
    assert text == text.strip(), "no padding"
    assert "\n" not in text, "one line only"
    assert 1 <= len(text) <= 200, len(text)
    assert "vacation" in text and "nap" in text, "cat priorities present"
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
