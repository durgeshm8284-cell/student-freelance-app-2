from PIL import Image, ImageDraw, ImageFont
import os
import random

def create_gradient(width, height, c1, c2):
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)
    for y in range(height):
        r = int(c1[0] + (c2[0] - c1[0]) * y / height)
        g = int(c1[1] + (c2[1] - c1[1]) * y / height)
        b = int(c1[2] + (c2[2] - c1[2]) * y / height)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    return image

def add_text_centered(img, text):
    draw = ImageDraw.Draw(img)
    width, height = img.size
    # approximate centering without loading a font file (using default)
    # Default font is very small, so we might just leave it as gradient 
    # or rely on the HTML overlay text which often exists. 
    # But user wants "images". Let's try to make them distinct by color.
    return img

def create_stock_images():
    # Gig Categories
    gigs = {
        'web_development': ((44, 62, 80), (52, 152, 219)), # Blue/Dark
        'graphic_design': ((142, 68, 173), (241, 196, 15)), # Purple/Yellow
        'content_writing': ((211, 84, 0), (236, 240, 241)), # Orange/White
        'video_editing': ((192, 57, 43), (44, 62, 80)), # Red/Dark
        'digital_marketing': ((39, 174, 96), (46, 204, 113)), # Green
        'generic_office': ((149, 165, 166), (189, 195, 199)) # Grey
    }

    print("Generating gig images...")
    os.makedirs('static/images/gigs', exist_ok=True)
    for name, (c1, c2) in gigs.items():
        img = create_gradient(800, 600, c1, c2)
        # draw a simple pattern relative to size
        draw = ImageDraw.Draw(img)
        draw.rectangle([50, 50, 750, 550], outline=(255,255,255), width=5)
        path = f'static/images/gigs/{name}.jpg'
        img.save(path, quality=90)
        print(f"Saved {path}")

    # Avatars
    print("Generating profile images...")
    os.makedirs('static/images/profiles', exist_ok=True)
    avatars = [
        ((52, 152, 219), (236, 240, 241)), # Blue/White
        ((231, 76, 60), (241, 196, 15)), # Red/Yellow
        ((155, 89, 182), (142, 68, 173)), # Purple
        ((26, 188, 156), (22, 160, 133)), # Teal
        ((241, 196, 15), (243, 156, 18)) # Orange
    ]

    for i, (c1, c2) in enumerate(avatars):
        img = create_gradient(200, 200, c1, c2)
        draw = ImageDraw.Draw(img)
        # Draw a "head" circle
        draw.ellipse([50, 50, 150, 150], fill=(255,255,255))
        path = f'static/images/profiles/avatar_{i+1}.jpg'
        img.save(path, quality=90)
        print(f"Saved {path}")

if __name__ == "__main__":
    create_stock_images()
