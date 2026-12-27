from PIL import Image
import matplotlib.pyplot as plt
image_path = 'C:/Users/admin/Desktop/DAV/files/sample_image.png'
try:
    img_pil = Image.open(image_path)
    print("Image read successfully using PIL")
    plt.imshow(img_pil)
    plt.title('Image (PIL)')
    plt.axis('off')
    plt.show()
except FileNotFoundError:
    print("PIL: Image not found, please check the path")
except Exception as e:
    print(f"Error using PIL: {e}")
