from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://deepti_db_user:cloud_08042006@cluster0.dz0asp0.mongodb.net/my_db?retryWrites=true&w=majority"

client = MongoClient(uri, server_api=ServerApi('1'))

db = client["my_db"]
col = db["emp"]

col.insert_one({"name": "Suhas", "age": 19})
#col.insert_many([{"name": "Arnold", "age": 19}, {"name": "Darvin", "age": 19}])
#col.delete_one({"name": "Arnold"})
print("All records:")
for doc in col.find():
    print(doc)
print("\nRetrieve particular record (name = 'Suhas'):")
record = col.find_one({"name": "Suhas"})
if record:
    print(record)
else:
    print("Record not found")
