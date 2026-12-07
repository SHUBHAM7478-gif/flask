from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId


app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017")

client.admin.command("ping")

print("MongoDB connected successfully!")

db = client['flask_db']
users_collection = db["users"]

@app.route("/")
def home():
    return "Flask is working"

@app.route("/add-user")
def add_user():
    user = {
        "name":"Shubham",
        "email": "subham123@gmail.com",
        "age": 21
    }
    result =users_collection.insert_one(user)
    return {
        "Message":"User inserted successfully",
        "id": str(result.inserted_id)
    }


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    results = users_collection.insert_one(data)
    return jsonify({
        "message": "User created successfully",
        "id": str(results.inserted_id)
    }), 201

@app.route("/users/bulk", methods=["POST"])
def create_user_bulk():
    data = request.get_json()
    results = users_collection.insert_many(data)

    ids = [str(user_id) for user_id in results.inserted_ids]

    return jsonify({
        "message": "User created successfully",
        "id": ids
    }), 201


@app.route("/users", methods=["GET"])
def get_users():
    users = users_collection.find()
    users_data = []
    for user in users:
        users_data.append({
            "id":str(user["_id"]),
            "name":user["name"],
            "email": user["email"]
        })
    return jsonify(users_data)

@app.route("/users/first", methods=["GET"])
def get_first_users():
    user = users_collection.find_one()
    if user is None:
        return jsonify({
            "message":"User not found"
        })
    return jsonify({
        "id":str(user["_id"]),
        "name":user["name"],
        "email":user["email"]
    })

@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    user = users_collection.find_one({
        "_id":ObjectId(user_id)
    })
    if user is None:
        return jsonify({
            "message":"user not found."
        })
    return jsonify({
        "id":str(user["_id"]),
        "name":user["name"],
        "email":user["email"]
    })

@app.route('/users/<user_id>', methods=["PUT"])
def update_user(user_id):
    user_id = ObjectId(user_id)
    data = request.get_json()

    result = users_collection.update_one(
        {"_id": user_id},
        {"$set": {
            "name": data.get("name"),
            "email": data.get("email"),
            "age": data.get("age")
        }}
    )


    if result.matched_count==0:
        return jsonify({
            "message":"User not Found"
        }), 404
    return jsonify({
        "message":"User update successfully"
    })

@app.route('/users-update/<user_id>', methods=['PATCH'])
def user_patch(user_id):
    user_id = ObjectId(user_id)
    data = request.get_json()
    update_data = {}

    if "name" in data:
        update_data['name']=data['name']
    if "email" in data:
        update_data['email']=data['email']
    if "age" in data:
        update_data['age']=data['age']

    if not update_data:
        return jsonify({
            "messsage":"No data provided for update"
        })
    result = users_collection.update_one(
        {"_id":user_id},
        {"$set":update_data}
    )
    if result.matched_count == 0:
        return jsonify({
            "message":"User Not Found"
        }), 404
    return jsonify({
        "message": "Updated successfully!"
    }), 201





@app.route("/users/<user_id>", methods=['DELETE'])
def delete_users(user_id):

    user = users_collection.delete_one({
        "_id":ObjectId(user_id)
    })
    if user.deleted_count==0:
        return jsonify({
            "message":"User not found"
        }), 404
    return jsonify({
        "message":"User Deleted successfully."
    }), 200


# @app.route("/users/delete-many", methods=['DELETE'])

if __name__ == "__main__":
    app.run(debug=True)