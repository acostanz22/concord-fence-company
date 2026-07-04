from PIL import Image

path = r"C:\Users\meetr\Projects\concord-fence-company\images\logo.png"
img = Image.open(path).convert("RGBA")
pixels = img.load()
width, height = img.size


def is_background(r, g, b):
    saturation = max(r, g, b) - min(r, g, b)
    if saturation > 26:
        return False
    if r < 205 or g < 205 or b < 205:
        return False
    if abs(r - g) > 20 or abs(g - b) > 20 or abs(r - b) > 20:
        return False
    return True


transparent = 0
for y in range(height):
    for x in range(width):
        r, g, b, a = pixels[x, y]
        if is_background(r, g, b):
            pixels[x, y] = (r, g, b, 0)
            transparent += 1

bbox = img.getbbox()
if bbox:
    img = img.crop(bbox)

# Resize for web while keeping aspect ratio
max_width = 480
if img.width > max_width:
    ratio = max_width / img.width
    new_size = (max_width, max(1, round(img.height * ratio)))
    img = img.resize(new_size, Image.Resampling.LANCZOS)

img.save(path, "PNG")
print(f"Saved: {path}")
print(f"Size: {img.size}")
print(f"Transparent pixels removed/kept: {transparent}")
