import os
import argparse
import numpy as np
from PIL import Image
import torch
from torchvision import transforms
import torchvision.transforms.functional as F
from pix2pix_turbo import Pix2Pix_Turbo

def run_model(input_image, prompt, model_name, output_dir,gamma, low_threshold = 100, high_threshold=200, model_path="",seed=42):

    # only one of model_name and model_path should be provided
    if model_name == '' != model_path == '':
        raise ValueError('Either model_name or model_path should be provided')

    os.makedirs(output_dir, exist_ok=True)

    # initialize the model
    model = Pix2Pix_Turbo(pretrained_name=model_name, pretrained_path=model_path)
    model.set_eval()
    image_path = input_image
    # make sure that the input image is a multiple of 8
    input_image = Image.open(input_image).convert('RGB')
    new_width = input_image.width - input_image.width % 8
    new_height = input_image.height - input_image.height % 8
    input_image = input_image.resize((new_width, new_height), Image.LANCZOS)
    bname = os.path.basename(image_path)

    # translate the image
    with torch.no_grad():
        image_t = F.to_tensor(input_image) < 0.5
        c_t = image_t.unsqueeze(0).cuda().float()
        torch.manual_seed(seed)
        B, C, H, W = c_t.shape
        noise = torch.randn((1, 4, H // 8, W // 8), device=c_t.device)
        output_image = model(c_t, prompt, deterministic=False, r=gamma, noise_map=noise)


        output_pil = transforms.ToPILImage()(output_image[0].cpu() * 0.5 + 0.5)

    
    #output_pil.save(os.path.join(output_dir, bname))
    torch.cuda.empty_cache()
    return output_pil
