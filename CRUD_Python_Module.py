"""
CRUD_Python_Module.py
CS 340 - Grazioso Salvare

Reusable MongoDB CRUD module for the Austin Animal Center outcomes data.
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """Provide CRUD operations for the AAC animals collection."""

    def __init__(self, username, password):
        """Create an authenticated connection to MongoDB."""
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin"
        )
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert one document and return True when acknowledged."""
        if not isinstance(data, dict) or not data:
            return False
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print(f"Create operation failed: {error}")
            return False

    def read(self, query):
        """Return all documents matching a query as a Python list."""
        if not isinstance(query, dict):
            return []
        try:
            return list(self.collection.find(query))
        except PyMongoError as error:
            print(f"Read operation failed: {error}")
            return []

    def update(self, query, update_data):
        """Update all matching documents and return modified count."""
        if (
            not isinstance(query, dict)
            or not isinstance(update_data, dict)
            or not update_data
        ):
            return 0
        try:
            result = self.collection.update_many(
                query,
                {"$set": update_data}
            )
            return result.modified_count
        except PyMongoError as error:
            print(f"Update operation failed: {error}")
            return 0

    def delete(self, query):
        """Delete all matching documents and return deleted count."""
        if not isinstance(query, dict):
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print(f"Delete operation failed: {error}")
            return 0
