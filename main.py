# Data must be returned in key-pairs as JSON.
# route/url must be defined
# Http method must be defined
# status code must be defined

from flask import Flask,jsonify,request
from sqlalchemy import create_engine,select
from sqlalchemy.orm import sessionmaker
from database import Base,User

app = Flask(__name__)

DATABASE_URL= "postgresql+psycopg2://postgres:C0717824020@localhost:5432/api"

engine=create_engine(DATABASE_URL,echo=False)

session = sessionmaker(bind=engine)
mysession=session()

Base.metadata.create_all(engine)

allowed_methods=["GET","POST","UPDATE","PATCH","ELETE"]

@app.route("/",methods=allowed_methods)
def home():
    method=request.method.upper()
    if method=="GET":
        return jsonify ({"Flask API Version":"1.0"}),200
    else:
        return jsonify ({"Message":"Method not allowed!"}),405

@app.route("/users",methods=allowed_methods)
def users():
    method=request.method.upper()
    if method=="GET":
        user_list=[]
        query=select(User)
        myuser=(mysession.scalars(query).all())

        for u in myuser:
            user_list.append({"id":u.id,"name":u.name,"location":u.location})
        return jsonify({"data":user_list}),200
    elif method=="POST":
        data = request.get_json()
        if data["name"] =="" or data["location"] =="":
            return jsonify({"msg":"name and location fields requered"}),403
        else:
            new_user= User(name=data["name"],location=data["location"])
            mysession.add(new_user)
            mysession.commit()
            return jsonify({"msg":"Successfully added user {data['name']} from {data[]'location']}"}),201
    else:
        return jsonify ({"Message":"Method not allowed!"}),405


        
app.run(debug=True)
