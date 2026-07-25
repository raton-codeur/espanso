from ruamel.yaml import YAML
import shutil
from load_src import load_src
from check_src import check_src
from define import INPUT_FILE, OUTPUT_FILE, MANUAL_CONFIG_FILE, MANUAL_CONFIG_DEST

yaml = YAML()
yaml.indent(mapping=2, sequence=4, offset=2)

with INPUT_FILE.open("r", encoding="utf-8") as f:
    a = yaml.load(f)

b = {
    "matches": []
}

load_src(a, b)

check_src(b)

with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    yaml.dump(b, f)

shutil.copy(
    MANUAL_CONFIG_FILE,
    MANUAL_CONFIG_DEST
)

print(f"config espanso chargée ✅")
