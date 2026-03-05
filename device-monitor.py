#!/usr/bin/env python3
from flask import Flask, jsonify
import json, sys

app = Flask(__name__)

def read_file(file_path):
    """Read file content and return as dictionary"""
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        return {"success": True, "content": content}
    except FileNotFoundError:
        return {"success": False, "error": "File not found"}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.route('/status', methods=['GET'])
def status():
    """Status check endpoint"""
    return jsonify(read_file(file))

if __name__ == '__main__':
    file = sys.argv[1]
    print("Monitoring:", file)
    if read_file(file)["success"]:
        app.run(debug=True, port=8000)
    else:        
        print("Error:", read_file(file)["error"])