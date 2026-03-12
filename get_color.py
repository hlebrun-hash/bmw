from PIL import Image

def get_dominant_colors(image_path, num_colors=10):
    img = Image.open(image_path)
    img = img.convert('RGB')
    
    # Resize to speed up calculation
    img.thumbnail((200, 200))
    
    # Quantize to 10 colors
    q = img.quantize(colors=10)
    palette = q.getpalette()
    
    colors = q.getcolors()
    colors.sort(key=lambda x: x[0], reverse=True)
    
    with open('colors_output.txt', 'w', encoding='utf-8') as f:
        for count, idx in colors[:num_colors]:
            r, g, b = palette[idx*3:idx*3+3]
            hex_color = "#{:02x}{:02x}{:02x}".format(r, g, b)
            f.write(f"Count: {count}, Hex: {hex_color}, RGB: ({r}, {g}, {b})\n")

get_dominant_colors('Gemini_Generated_Image_nymecynymecynyme.png')
