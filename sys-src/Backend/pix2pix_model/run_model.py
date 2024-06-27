import os
import argparse
import numpy as np
from PIL import Image
import torch
from torchvision import transforms
import torchvision.transforms.functional as F
import sys
import base64
import io

sys.path.append("pix2pix_model")
from pix2pix_turbo import Pix2Pix_Turbo

def run_model(input_image, prompt, gamma, low_threshold = 100, high_threshold=200, seed=42):    

    # initialize the model
    model = Pix2Pix_Turbo(pretrained_name="sketch_to_image_stochastic")
    model.set_eval()    
    # make sure that the input image is a multiple of 8    
    input_image_bytes = base64.b64decode(input_image)        
    input_image = Image.open(io.BytesIO(input_image_bytes))

    new_width = input_image.width - input_image.width % 8
    new_height = input_image.height - input_image.height % 8
    input_image = input_image.resize((new_width, new_height), Image.LANCZOS)
    input_image = input_image.convert('RGB')
    image_t = F.to_tensor(input_image) > 0.5

    # translate the image
    with torch.no_grad():
        image_t = F.to_tensor(input_image) < 0.5
        c_t = image_t.unsqueeze(0).float()
        torch.manual_seed(seed)
        B, C, H, W = c_t.shape
        noise = torch.randn((1, 4, H // 8, W // 8), device=c_t.device)
        output_image = model(c_t, prompt, deterministic=False, r=gamma, noise_map=noise)

        output_pil = transforms.ToPILImage()(output_image[0].cpu() * 0.5 + 0.5) 
    
    return output_pil
