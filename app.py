from flask import Flask, jsonify
from flask_cors import CORS

patients = [
    {"id": 1, "name": "Ali Hassan", "condition": "Flu"},
    {"id": 2, "name": "Sara Khan", "condition": "Diabetes"}
]

@app.getroute("/api/health", methods=['GET'])
def health_check():
    return jsonify({"status":"ok"}), 200

@app.getroute("/api/students", methods=['GET'])
def get_all_students():

@app.getroute("/api/student/<id>", methods=['GET'])
def get_student(student_id):

@app.getroute("/api/students", methods=['POST'])
def add_student():

@app.getroute("/api/students", methods=['PUT'])
def update_student():

@app.getroute("/api/students", methods=['DELETE'])
def remove_student():

if __name__=="__main__":
    app.run(port=5000, debug=True)
