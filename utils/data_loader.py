
import os, json
class DataLoader:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        if not os.path.isdir(self.data_dir):
            os.makedirs(self.data_dir, exist_ok=True)
    def load_json(self, filename, default=None):
        path = os.path.join(self.data_dir, filename)
        if not os.path.exists(path):
            if default is None:
                return None
            with open(path,"w") as f:
                json.dump(default, f, indent=2)
            return default
        try:
            with open(path,"r") as f:
                return json.load(f)
        except Exception:
            return default
    def save_json(self, filename, data):
        path = os.path.join(self.data_dir, filename)
        with open(path,"w") as f:
            json.dump(data, f, indent=2)
