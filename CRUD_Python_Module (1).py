"""
CRUD Python Module for MongoDB
Grazioso Salvare - Austin Animal Center Database Interface
CS 340 Project One
Student: Antonio Porter
Date: June 6, 2026
This module provides full CRUD (Create, Read, Update and Delete) functionality for the Austin Animal Center database in MongoDB
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure, ServerSelectionTimeoutError
import sys


class CRUD:
    """
    CRUD class for MongoDB operations.
    Handles connection to MongoDB and provides insert/find methods.
    """
    
    def __init__(self, username, password, host='127.0.0.1', port=27017, auth_db='admin'):
        """
        Initialize the CRUD object and establish MongoDB connection.
        
        Args:
            username (str): MongoDB username
            password (str): MongoDB password
            host (str): MongoDB server host (default: '127.0.0.1')
            port (int): MongoDB server port (default: 27017)
            auth_db (str): Authentication database (default: 'admin')
        
        Returns:
            None
        """
        self.client = None
        self.database = None
        self.collection = None
        
        try:
            # Construct connection URI
            uri = f"mongodb://{username}:{password}@{host}:{port}/?authSource={auth_db}"
            
            # Create MongoDB client
            self.client = MongoClient(uri, serverSelectionTimeoutMS=5000)
            
            # Test connection
            self.client.admin.command('ping')
            print(f"Successfully connected to MongoDB as {username}")
            
            # Set database (aac)
            self.database = self.client['aac']
            
            # Set collection (animals)
            self.collection = self.database['animals']
            
        except ConnectionFailure as e:
            print(f"Failed to connect to MongoDB: {e}")
            self.client = None
        except ServerSelectionTimeoutError as e:
            print(f"Server selection timeout: {e}")
            self.client = None
        except Exception as e:
            print(f"Unexpected error during connection: {e}")
            self.client = None
    
    def create(self, data):
        """
        Insert a document into the MongoDB collection.
        
        Args:
            data (dict): Key/value pairs to insert as a document
            
        Returns:
            bool: True if insert successful, False otherwise
        """
        # Check if connection exists
        if self.client is None:
            print("Error: No database connection")
            return False
        
        # Validate input
        if not isinstance(data, dict):
            print("Error: Input must be a dictionary")
            return False
        
        if not data:
            print("Error: Cannot insert empty document")
            return False
        
        try:
            # Insert the document
            result = self.collection.insert_one(data)
            
            # Check if insert was successful
            if result.inserted_id:
                print(f"Successfully inserted document with _id: {result.inserted_id}")
                return True
            else:
                print("Insert failed: No _id returned")
                return False
                
        except OperationFailure as e:
            print(f"Database operation failed: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error during insert: {e}")
            return False
    
    def read(self, query=None):
        """
        Query for documents in the MongoDB collection.
        
        Args:
            query (dict): Key/value lookup pair for find() API call.
                          If None or empty dict, returns all documents.
            
        Returns:
            list: List of documents matching query, empty list if none found or error
        """
        # Check if connection exists
        if self.client is None:
            print("Error: No database connection")
            return []
        
        # Default query to empty dict (returns all documents)
        if query is None:
            query = {}
        
        # Validate input
        if not isinstance(query, dict):
            print("Error: Query must be a dictionary")
            return []
        
        try:
            # Execute find query - returns cursor
            cursor = self.collection.find(query)
            
            # Convert cursor to list of documents
            results = list(cursor)
            
            print(f"Query found {len(results)} document(s)")
            return results
            
        except OperationFailure as e:
            print(f"Database operation failed: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error during query: {e}")
            return []
    
    def close(self):
        """
        Close the MongoDB connection.
        """
        if self.client:
            self.client.close()
            print("MongoDB connection closed")