
from pymongo import MongoClient
import os

MONGO_URI = os.environ.get("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["edutrack"]
collection = db["students"]

def add_student(student):
    collection.insert_one(student)

def get_students():
    return list(collection.find({}, {"_id": 0}))
