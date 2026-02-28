from PIL import Image
import numpy as np
import random

# Generate random positions using key
def generate_seed(key):
    random.seed(key)


# Encrypt Function
def encrypt_image(input_image, output_image, key):

    img = Image.open(input_image)
    img_array = np.array(img)

    rows, cols, channels = img_array.shape

    generate_seed(key)

    # Shuffle pixels
    flat_pixels = img_array.reshape(-1, channels)

    indices = list(range(len(flat_pixels)))
    random.shuffle(indices)

    encrypted_pixels = flat_pixels[indices]

    encrypted_array = encrypted_pixels.reshape(rows, cols, channels)

    encrypted_img = Image.fromarray(encrypted_array.astype('uint8'))
    encrypted_img.save(output_image)

    print("✅ Image Encrypted Successfully!")


# Decrypt Function
def decrypt_image(input_image, output_image, key):

    img = Image.open(input_image)
    img_array = np.array(img)

    rows, cols, channels = img_array.shape

    generate_seed(key)

    flat_pixels = img_array.reshape(-1, channels)

    indices = list(range(len(flat_pixels)))
    random.shuffle(indices)

    decrypted_pixels = np.zeros_like(flat_pixels)

    for i, j in enumerate(indices):
        decrypted_pixels[j] = flat_pixels[i]

    decrypted_array = decrypted_pixels.reshape(rows, cols, channels)

    decrypted_img = Image.fromarray(decrypted_array.astype('uint8'))
    decrypted_img.save(output_image)

    print("✅ Image Decrypted Successfully!")


print("========== ADVANCED IMAGE ENCRYPTION ==========")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Choose option: ")

if choice == "1":

    inp = input("Enter image name: ")
    out = input("Encrypted file name: ")
    key = int(input("Secret Key: "))

    encrypt_image(inp,out,key)


elif choice == "2":

    inp = input("Enter encrypted image: ")
    out = input("Output image name: ")
    key = int(input("Secret Key: "))

    decrypt_image(inp,out,key)


else:
    print("Invalid Option")
