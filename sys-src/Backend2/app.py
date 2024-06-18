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

# mongoclient = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
mongoclient = pymongo.MongoClient("mongodb://root:example@mongo:27017/")
mongoDB = mongoclient["MongoDB"]

imageHistory = mongoDB["imageHistory"]

@login_manager.user_loader
def loader_user(user_id):
    logger.info(f"XXXXXXXX: {user_id}")
    x = Users.query.get(user_id)
    logger.info(f"YYYYYYYYY: {x.username}")
    
    return x
 
 
@app.route('/signup', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = Users(username=request.form.get("username"),
                     password=request.form.get("password"))
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("login"))

    # return render_template("sign_up.html")
    return render_template("index.html")
 
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = Users.query.filter_by(
            username=request.form.get("username")).first()
        if user.password == request.form.get("password"):
            login_user(user)
            return redirect(url_for("index"))

    # return render_template("login.html")
    return render_template("index.html")
 
@app.route("/logout", methods=["GET", "POST"])
def logout():
    logout_user()
    # return redirect(url_for("index"))
    return render_template("index.html")
    # return redirect(url_for("login"))

@app.route('/generateImage', methods=['POST'])
def predict():    
    data = json.loads(request.json)    
    image = run_model(data['input_image'][1:], data['prompt'], data['gamma'], data['seed'])
    
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = str(base64.b64encode(buffered.getvalue()))

    document = {"inputImage": data['input_image'][1:], "prompt": data['prompt'], "gamma": data['gamma'], "seed": data['seed'], "outputImage": img_str}
    insertDocumentMongo(collection=imageHistory, document=document)
    return {'image': img_str}
 

@app.route('/generateImageMock', methods=['POST'])
def returnTestImage():    
    with open('./static_permanent/Image_test.png', 'rb') as img_file:
        img_data = img_file.read()
        
    return {'image': str(base64.b64encode(img_data).decode('utf-8'))}

@app.route("/gallery", methods=["GET", "POST"])
def imageGallery():
    if request.method == "POST":
        return bson.json_util.dumps(mongoDB["imageHistory"].find({}))
    
    return render_template("index.html")
 
@app.route("/")
@login_required
def index():
    return render_template("index.html")

def insertDocumentMongo(collection, document):    
    collection.insert_one(document)
 
 
if __name__ == "__main__":
    app.run()
