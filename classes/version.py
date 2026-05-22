# version.py
from pathlib    import Path
from datetime   import datetime
import hashlib
import json

class BuildTracker:
    """ Отслеживание количества сборок проекта """
    def __init__(self, project_path=".", json_path="version.json", algorithm="sha256"):
        self._project_path  = project_path
        self._json_path     = json_path
        self._algorithm     = algorithm
        self._state         = self._load()
        self._update()

    def _load(self):
        path = Path(self._json_path)
        if path.exists():
            return json.loads(path.read_text())
        return {
            "build":        0,
            "hash":         None,
            "version":      None,
            "time":         datetime.now().timestamp()
        }

    def _save(self):
        path = Path(self._json_path)
        text = json.dumps(self._state)
        path.write_text(text)

    def _update(self):
        value = self._hash()
        if value != self._state["hash"]:
            self._state["time"]   = datetime.now().timestamp()
            self._state["hash"]   = value
            self._state["build"] += 1
            self._save()

    def _hash(self):
        hasher = hashlib.new(self._algorithm)
        folder = Path(self._project_path)
        output = Path(self._json_path)
        for entry in folder.rglob("*.*"):
            if entry.is_file() and entry != output:
                flag = True
                for parent in entry.parents:
                    if parent.name and parent.name[0] in ['.', '_']:
                        flag = False
                        break
                if flag:
                    hasher.update(entry.read_bytes())
        return hasher.hexdigest()

    def version(self):
        return str(self._state["version"])

