import json
from pathlib import Path
from flask import jsonify, request
from backend import app

DATA_PATH = Path(__file__).resolve().parent / 'data' / 'pictures.json'
with DATA_PATH.open() as f:
    data = json.load(f)

@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data)


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    for picture in data:
        if picture["id"] == id:
            return picture
    return {"message": "picture not found"}, 404


@app.route("/picture", methods=["POST"])
def create_picture():
    picture_in = request.json
    for picture in data:
        if picture_in["id"] == picture["id"]:
            return {
                "Message": f"picture with id {picture_in['id']} already present"
            }, 302
    data.append(picture_in)
    return picture_in, 201


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    picture_in = request.json
    for index, picture in enumerate(data):
        if picture["id"] == id:
            data[index] = picture_in
            return picture_in, 201
    return {"message": "picture not found"}, 404


@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    for index, picture in enumerate(data):
        if picture["id"] == id:
            data.pop(index)
            return "", 204
    return {"message": "picture not found"}, 404

@app.route("/health", methods=["GET"])
def health():
    return {"status": "OK"}, 200


@app.route("/count", methods=["GET"])
def count():
    return {"length": len(data)}, 200
