from flask import Flask, request, jsonify
import numpy as np
from run_model import run_model

app = Flask(__name__)

@app.route('/modelapi', methods=['POST'])
def predict():
    
    data = request.json
    
    image = run_model(data['input_image'], data['prompt'], data['model_name'], data['output_dir'], data['gamma'], data['low_threshold'], data['high_threshold'], data['model_path'], data['seed'])

    
    return jsonify({'image': image})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001)
