# routes.py
from flask import Blueprint, request, jsonify
from db import get_db 
import models

bp = Blueprint('api', __name__)

@bp.route('/')
def home():
    return "User Management System"

@bp.route('/users', methods=['GET'])
def get_users():
    users = models.fetch_all_users(get_db())
    return jsonify([dict(u) for u in users])

@bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    u = models.fetch_user(get_db(), user_id)
    if u:
        return jsonify(dict(u))
    return "User not found", 404

@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json(force=True, silent=True)
    if not data or not all(k in data for k in ('name','email','password')):
        return "Invalid input", 400
    user_id = models.insert_user(get_db(), data['name'], data['email'], data['password'])
    return jsonify({"user_id": user_id}), 201

@bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json(force=True, silent=True)
    if not data or not data.get('name') or not data.get('email'):
        return "Invalid input", 400
    models.update_user(get_db(), user_id, data['name'], data['email'])
    return "User updated", 200

@bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    models.delete_user(get_db(), user_id)
    return "User deleted", 200

@bp.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')
    if not name:
        return "Please provide a name to search", 400
    results = models.search_users(get_db(), name)
    return jsonify([dict(u) for u in results])

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(force=True, silent=True)
    if not data or not data.get('email') or not data.get('password'):
        print("Raw data:", request.data)
        print("Parsed JSON:", data)
        return "Invalid input", 400
    user_id = models.authenticate_user(get_db(), data['email'], data['password'])
    if user_id:
        return jsonify({"status":"success","user_id":user_id})
    return jsonify({"status":"failed"}), 200
