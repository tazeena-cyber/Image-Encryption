from PIL import Image
import numpy as np

# Encrypt Function
def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    img_array = np.array(img)

    # Simple encryption: add key value to pixels
    encrypted_array = (img_array + key) % 256

    encrypted_img = Image.fromarray(encrypted_array.astype('uint8'))
    encrypted_img.save(output_image)

    print("✅ Image Encrypted Successfully!")


# Decrypt Function
def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    img_array = np.array(img)

    # Reverse encryption
    decrypted_array = (img_array - key) % 256

    decrypted_img = Image.fromarray(decrypted_array.astype('uint8'))
    decrypted_img.save(output_image)

    print("✅ Image Decrypted Successfully!")


# Menu
print("Image Encryption Tool")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Choose option: ")

if choice == "1":
    inp = input("Enter input image: ")
    out = input("Enter output image: ")
    key = int(input("Enter numeric key: "))
    encrypt_image(inp, out, key)

elif choice == "2":
    inp = input("Enter encrypted image: ")
    out = input("Enter output image: ")
    key = int(input("Enter numeric key: "))
    decrypt_image(inp, out, key)

else:
    print("Invalid option")
