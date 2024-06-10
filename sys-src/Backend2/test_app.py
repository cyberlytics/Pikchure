import unittest
from flask import Flask, request, jsonify
from flask_testing import TestCase
import base64

# Assuming this is the Flask app
app = Flask(__name__)

@app.route('/generateImageMock', methods=['GET'])
def predict():
    with open('./static_permanent/Image_test.png', 'rb') as image_file:
        image_data = image_file.read()
    return {'image': base64.b64encode(image_data).decode('utf-8')}

# Test class using Flask-Testing
class MyTest(TestCase):

    def create_app(self):
        # Configure the app for testing
        app.config['TESTING'] = True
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

if __name__ == '__main__':
    unittest.main()
