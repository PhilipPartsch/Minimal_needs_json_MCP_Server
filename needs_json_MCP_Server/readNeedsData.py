
from pathlib import Path
import json

def readNeedsData() -> dict:
    """Get needs data."""
    p = Path(__file__)
    p = p.parent # get folder of current file
    p = p / ".." / "tests" / "data" / "needs.json"
    needs_json_path = p.resolve()

    print("Reading needs JSON from:", str(needs_json_path))

    if needs_json_path.exists():
        with open(str(needs_json_path)) as data_file:
            data = json.load(data_file)

        current_version = data.get("current_version", "")
        needs = data.get("versions", {}).get(current_version, {}).get("needs", {})

        return needs
    else:
        return {}

def getNeedFromNeeds(needs: dict, need_id: str) -> dict:
    """Get need from needs data."""
    if need_id is None or need_id == "":
        return {}
    return needs.get(need_id, {})

def getFirstNeedFromNeeds(needs: dict) -> dict:
    """Get first need value from needs data."""
    if not needs:
        return {}
    if len(needs) == 0:
        return {}
    return needs[list(needs.keys())[0]]


if __name__ == "__main__":
    needs_data = readNeedsData()

    first_need = getFirstNeedFromNeeds(needs_data)
    print("First need:", first_need)
