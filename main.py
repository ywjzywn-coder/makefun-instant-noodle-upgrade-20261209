from pathlib import Path


sentence = "Brown a tablespoon of butter until it smells like toasted hazelnuts, then stir it into instant noodles for a silky, golden broth that hugs every springy strand."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(sentence, encoding="utf-8")
