from rembg import remove
from PIL import Image

# Load original image
input_image = Image.open("img1.jpeg")

# Remove background
output_image = remove(input_image)

# Save transparent image
output_image.save("output.png")

print("Background removed successfully!")