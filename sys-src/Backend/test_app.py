
import unittest
from flask import Flask, request, jsonify
from flask_testing import TestCase
import base64
from PIL import Image
import pymongo
import io
import json
import os
from pix2pix_model.run_model import run_model
from app import insertDocumentMongo, Users, db, app

# Assuming this is the Flask app
# app = Flask(__name__)

# @app.route('/generateImageMock', methods=['GET'])
# def returnImage():
#     with open('./static_permanent/Image_test.png', 'rb') as image_file:
#         image_data = image_file.read()
#     return {'image': base64.b64encode(image_data).decode('utf-8')}

# @app.route('/generateImage', methods=['POST'])
# def predict():    
#     data = json.loads(request.json)    
#     image = run_model(data['input_image'][1:], data['prompt'], data['gamma'], data['seed'])
    
#     buffered = io.BytesIO()
#     image.save(buffered, format="PNG")
#     img_str = str(base64.b64encode(buffered.getvalue()))
    
#     return {'image': img_str}

# Test class using Flask-Testing
class MyTest(TestCase):

    def create_app(self):
        # Configure the app for testing
        app.config['TESTING'] = True
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite://"
        return app

    def test_generate_image_mock(self):
        # Send GET request to the endpoint
        response = self.client.get('/generateImageMock')

        # Assert the response status code
        self.assertEqual(response.status_code, 200)

        # Assert the response data
        with open('./static_permanent/Image_test.png', 'rb') as image_file:
            expected_image_data = image_file.read()
        expected_image = base64.b64encode(expected_image_data).decode('utf-8')

        response_data = response.json
        self.assertIn('image', response_data)
        self.assertEqual(response_data['image'], expected_image)

   
    def test_generate_image(self):
        # Prepare test data                
        img = Image.open('./static_permanent/sketch_input.png')
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = str(base64.b64encode(buffered.getvalue()))
        
        test_data = json.dumps({
            'input_image': img_str,
            'prompt': 'ethereal fantasy concept art of an asteroid. magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy',
            'gamma': 0.4,
            'seed': 42
        })

        # Send POST request to the endpoint
        response = self.client.post('/generateImage', json=test_data)
        # Assert the response status code
        self.assertEqual(response.status_code, 200)        

        # Assert the response data
        sketch_out = Image.open('./static_permanent/sketch_output.png')
        buffered = io.BytesIO()
        sketch_out.save(buffered, format="PNG")
        out_str = str(base64.b64encode(buffered.getvalue()))

        response_data = response.json
        
        self.assertIn('image', response_data)        
        #self.assertEqual(response_data['image'], out_str)   

    def test_mongo_insert(self):
        MONGO_URI = "mongodb://root:example@mongo:27017/"
        mongoclient = pymongo.MongoClient(MONGO_URI)
        mongoDB = mongoclient["MongoDB"]

        # imageHistory = mongoDB["imageHistory"]
        # Use special collection so that artifacts from previous tests don't affect the current test run
        imageHistory = mongoDB["justForTesting"]
        imageHistory.drop()

        img_input = Image.open('./static_permanent/sketch_input.png')
        buffered_input = io.BytesIO()
        img_input.save(buffered_input, format="PNG")
        img_input_str = str(base64.b64encode(buffered_input.getvalue()))
        
        img_output = Image.open('./static_permanent/sketch_output.png')
        buffered_output = io.BytesIO()
        img_output.save(buffered_output, format="PNG")
        img_output_str = str(base64.b64encode(buffered_output.getvalue()))

        document ={
            'input_image': img_input_str,
            'prompt': 'ethereal fantasy concept art of an asteroid. magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy',
            'gamma': 0.4,
            'seed': 42,
            'output_image': img_output_str
        }

        insertDocumentMongo(imageHistory, document)
        query = {"gamma": 0.4}
        doc = imageHistory.find(query)
        for x in doc:
            self.assertIn('_id', x.keys())
            self.assertIn('input_image', x.keys())
            self.assertIn('prompt', x.keys())
            self.assertIn('gamma', x.keys())
            self.assertIn('seed', x.keys())
            self.assertIn('output_image', x.keys())

            self.assertEqual(x['gamma'], 0.4)
            self.assertEqual(x['prompt'], 'ethereal fantasy concept art of an asteroid. magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy')
            self.assertEqual(x['seed'], 42)
            
    def test_homepage_redirects_to_login_if_user_isnt_authenticated(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
            
    def test_signup_page_exists(self):
        response = self.client.get("/signup")
        self.assertEqual(response.status_code, 200)

    def test_signup_page_user_doesnt_exist_yet(self):
        db.create_all()
        
        response = self.client.post("/signup", data={"username": "test", "password": "123"})
        db.session.commit()
        
        self.assertEqual(response.status_code, 302)
        assert Users.query.filter_by(username="test").first() != None
        
        db.session.remove()
        db.drop_all()
        
    def test_signup_page_user_already_exists(self):
        db.create_all()
        user = Users(username="test", password="123")
        db.session.add(user)
        db.session.commit()
        
        response = self.client.post("/signup", data={"username": "test", "password": "123"})
        
        self.assertEqual(response.status_code, 200)
        
        db.session.remove()
        db.drop_all()

    def test_login_page_exists(self):
        response = self.client.get("/login")
        self.assertEqual(response.status_code, 200)

    def test_login_page_user_doesnt_exist_yet(self):
        db.create_all()
        
        response = self.client.post("/login", data={"username": "test", "password": "123"})
        
        self.assertEqual(response.status_code, 200)
        assert Users.query.filter_by(username="test").first() == None
        
        db.session.remove()
        db.drop_all()

    def test_login_page_wrong_user_password(self):
        db.create_all()
        user = Users(username="test", password="123")
        db.session.add(user)
        db.session.commit()
        
        response = self.client.post("/login", data={"username": "test", "password": "wrong_password"})
        
        self.assertEqual(response.status_code, 200)
        
        db.session.remove()
        db.drop_all()

    def test_login_page_successful_login(self):
        db.create_all()
        user = Users(username="test", password="123")
        db.session.add(user)
        db.session.commit()
        
        response = self.client.post("/login", data={"username": "test", "password": "123"})
        
        self.assertEqual(response.status_code, 302)
        
        db.session.remove()
        db.drop_all()
        
    def test_logout_page_exists(self):
        response = self.client.get("/logout")
        self.assertEqual(response.status_code, 200)

    def test_gallery_page_exists(self):
        response = self.client.get("/gallery")
        self.assertEqual(response.status_code, 200)
        
    def test_gallery_page_get_user_images(self):
        MONGO_URI = "mongodb://root:example@mongo:27017/"
        mongoclient = pymongo.MongoClient(MONGO_URI)
        mongoDB = mongoclient["MongoDB"]

        # imageHistory = mongoDB["imageHistory"]
        # Use special collection so that artifacts from previous tests don't affect the current test run
        imageHistory = mongoDB["test"]
        imageHistory.drop()

        img_input = Image.open('./static_permanent/sketch_input.png')
        buffered_input = io.BytesIO()
        img_input.save(buffered_input, format="PNG")
        img_input_str = str(base64.b64encode(buffered_input.getvalue()))
        
        img_output = Image.open('./static_permanent/sketch_output.png')
        buffered_output = io.BytesIO()
        img_output.save(buffered_output, format="PNG")
        img_output_str = str(base64.b64encode(buffered_output.getvalue()))

        document ={
            'input_image': img_input_str,
            'prompt': 'ethereal fantasy concept art of an asteroid. magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy',
            'gamma': 0.4,
            'seed': 42,
            'output_image': img_output_str
        }

        insertDocumentMongo(imageHistory, document)

        response = self.client.post("/gallery", json={"username": "test"})
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        assert len(data) == 1
        assert isinstance(data, list) == True
        
        data = data[0]
        self.assertIn('_id', data.keys())
        self.assertIn('input_image', data.keys())
        self.assertIn('prompt', data.keys())
        self.assertIn('gamma', data.keys())
        self.assertIn('seed', data.keys())
        self.assertIn('output_image', data.keys())
        self.assertEqual(data['gamma'], 0.4)
        self.assertEqual(data['prompt'], 'ethereal fantasy concept art of an asteroid. magnificent, celestial, ethereal, painterly, epic, majestic, magical, fantasy art, cover art, dreamy')
        self.assertEqual(data['seed'], 42)

    def test_sqlalchemy_insert_and_get_user(self):
        db.create_all()
        user = Users(username="test", password="123")
        db.session.add(user)
        db.session.commit()
        
        assert user in db.session
        assert Users.query.filter_by(id=user.id).first() != None
        
        db.session.remove()
        db.drop_all()
        
    def test_sqlalchemy_get_nonexisting_user(self):
        db.create_all()
        self.assertEqual(Users.query.filter_by(username="Nonexisting").first(), None)
        
        db.session.remove()
        db.drop_all()

if __name__ == '__main__':
    unittest.main()
