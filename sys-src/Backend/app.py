import bson.json_util
from flask import Flask, render_template, request, url_for, redirect, Blueprint
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
import logging
import sys
import base64
import json
import io
import pymongo
import bson

sys.path.append("pix2pix_model")
from pix2pix_model.run_model import run_model

logger = logging.getLogger('Backend')
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s - %(name)s %(message)s')
ch.setFormatter(formatter)
logger.addHandler(ch)
 
app = Flask(__name__)
blueprint = Blueprint("permanent", __name__, static_url_path="/static_permanent", static_folder="static_permanent")
app.register_blueprint(blueprint)
# app.add_url_rule('/static_permanent/<path:filename>', endpoint='static_permanent',
#                  view_func=app.send_static_file)
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:postgres@postgresql"
app.config["SECRET_KEY"] = "cV^A]t>P+EEnH9f4!A48gWp{BuRYk>qYhdXbfNlhcMU{:x;&+[n{}XQy1`1c_o"
db = SQLAlchemy()
 
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
 
class Users(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(250), unique=True, nullable=False)
    password = db.Column(db.String(250), nullable=False)
 
db.init_app(app)
 
with app.app_context():
    db.create_all()

# MONGO_URI = "mongodb://127.0.0.1:27017/"
MONGO_URI = "mongodb://root:example@mongo:27017/"
mongoclient = pymongo.MongoClient(MONGO_URI)
mongoDB = mongoclient["MongoDB"]

imageHistory = mongoDB["imageHistory"]

@login_manager.user_loader
def loader_user(user_id):
    return Users.query.get(user_id)
 
@app.route('/signup', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = Users(username=request.form.get("username"),
                     password=request.form.get("password"))
        
        if not Users.query.filter_by(username=user.username).first():
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("login"))
        else:
            # Use two different keys for 'signup' and 'login' to prevent error messages from being carried over
            # when switching between views.
            return render_index_html(frontend_data=json.dumps({"signup_error": "Username already exists"}))

    # 'data'-attribute always has to be passed as context for render_template even if empty,
    # because otherwise flask crashes because the script-tag in 'index.html' requires data
    # to be sent.
    return render_index_html()
 
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = Users.query.filter_by(username=request.form.get("username")).first()

        if not user or user.password != request.form.get("password"):
            return render_index_html(frontend_data=json.dumps({"login_error": "Invalid username or password"}))
        else:
            login_user(user)
            return redirect(url_for("index"))

    return render_index_html()
 
@app.route("/logout", methods=["GET", "POST"])
def logout():
    logout_user()
    return render_index_html()

@app.route('/generateImage', methods=['POST'])
def predict():    
    # logger.info(request.json)
    logger.info(type(request.json))
    #print(request.json['prompt'])
    image = run_model(request.json['input_image'], request.json['prompt'], request.json['gamma'], request.json['seed'])
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = str(base64.b64encode(buffered.getvalue()))

    document = {"inputImage": request.json['input_image'], "prompt": request.json['prompt'], "gamma": request.json['gamma'], "seed": request.json['seed'], "outputImage": img_str}
    insertDocumentMongo(collection=mongoDB[request.json["username"]], document=document)
    logger.log(20, img_str)
    #print(img_str)
    return json.dumps({'image': img_str})
 

@app.route('/generateImageMock', methods=['GET', 'POST'])
def returnTestImage():    
    with open('./static_permanent/Image_test.png', 'rb') as img_file:
        img_data = img_file.read()
        
    return {'image': str(base64.b64encode(img_data).decode('utf-8'))}

@app.route("/gallery", methods=["GET", "POST"])
def imageGallery():
    if request.method == "POST":
        try:
            return bson.json_util.dumps(mongoDB[request.json["username"]].find({}))
        except:
            return json.dumps([])
    
    return render_index_html()
 
@app.route("/")
@login_required
def index():
    logger.info(current_user.username)
    return render_index_html(frontend_data=json.dumps({"username": current_user.username}))

def render_index_html(frontend_data=json.dumps({})):
    return render_template("index.html", data=frontend_data)

def insertDocumentMongo(collection, document):    
    collection.insert_one(document)
 
 
if __name__ == "__main__":
    app.run()
