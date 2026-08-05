import os
import json
import datetime
from bson import ObjectId

DB_FILE = os.path.join(os.path.dirname(__file__), 'mock_db.json')

class JSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        if isinstance(obj, datetime.datetime):
            return obj.isoformat()
        return super().default(obj)

def parse_isoformat(s):
    try:
        return datetime.datetime.fromisoformat(s)
    except Exception:
        return s

class MockCollection:
    def __init__(self, name, db):
        self.name = name
        self.db = db
        self.data = self.db._data.get(name, [])

    def _save(self):
        self.db._data[self.name] = self.data
        self.db.save()

    def insert_one(self, doc):
        if '_id' not in doc:
            doc['_id'] = str(ObjectId())
        elif isinstance(doc['_id'], ObjectId):
            doc['_id'] = str(doc['_id'])
        self.data.append(doc)
        self._save()
        class InsertResult:
            inserted_id = doc['_id']
        return InsertResult()

    def find_one(self, query, projection=None):
        for doc in self.data:
            match = True
            for k, v in query.items():
                if str(doc.get(k)) != str(v):
                    match = False
                    break
            if match:
                res = doc.copy()
                if projection and isinstance(projection, dict):
                    if projection.get('password') == 0:
                        res.pop('password', None)
                return res
        return None

    def find(self, query):
        results = []
        for doc in self.data:
            match = True
            for k, v in query.items():
                if str(doc.get(k)) != str(v):
                    match = False
                    break
            if match:
                results.append(doc.copy())
        return results

    def update_one(self, query, update_data):
        doc = self.find_one(query)
        if not doc:
            return
        
        # apply changes
        if '$set' in update_data:
            for k, v in update_data['$set'].items():
                doc[k] = v
        if '$unset' in update_data:
            for k in update_data['$unset'].keys():
                doc.pop(k, None)
                
        # update in array
        for i, d in enumerate(self.data):
            if d.get('_id') == doc.get('_id'):
                self.data[i] = doc
                break
        self._save()

    def delete_one(self, query):
        doc = self.find_one(query)
        if doc:
            for i, d in enumerate(self.data):
                if d.get('_id') == doc.get('_id'):
                    del self.data[i]
                    self._save()
                    break

    def delete_many(self, query):
        initial_len = len(self.data)
        new_data = []
        for doc in self.data:
            match = True
            for k, v in query.items():
                if str(doc.get(k)) != str(v):
                    match = False
                    break
            if not match:
                new_data.append(doc)
        
        if len(new_data) < initial_len:
            self.data = new_data
            self._save()

class MockDB:
    def __init__(self):
        self.collections = {}
        self._data = {}
        self.load()

    def load(self):
        if os.path.exists(DB_FILE):
            try:
                with open(DB_FILE, 'r') as f:
                    self._data = json.load(f)
                    # Convert iso format strings back to datetime objects where relevant
                    for col, docs in self._data.items():
                        for doc in docs:
                            for k, v in doc.items():
                                if isinstance(v, str) and (k.endswith('_at') or k.endswith('_expires')):
                                    doc[k] = parse_isoformat(v)
            except Exception as e:
                print(f"Error loading mock DB: {e}")
                self._data = {}

    def save(self):
        with open(DB_FILE, 'w') as f:
            json.dump(self._data, f, cls=JSONEncoder, indent=2)

    def __getitem__(self, name):
        if name not in self.collections:
            self.collections[name] = MockCollection(name, self)
        return self.collections[name]
