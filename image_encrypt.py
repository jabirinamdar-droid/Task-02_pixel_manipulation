from PIL import Image

def encrypt_image(key):
    img = Image.open("input.jpeg")
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            pixels[i, j] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    img.save("encrypted.png")
    print("Encrypted image saved")

def decrypt_image(key):
    img = Image.open("encrypted.png")
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            pixels[i, j] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    img.save("decrypted.png")
    print("Decrypted image saved")

print("1 = Encrypt Image")
print("2 = Decrypt Image")
choice = int(input("Enter choice: "))

key = int(input("Enter key (number): "))

if choice == 1:
    encrypt_image(key)
elif choice == 2:
    decrypt_image(key)
else:
    print("Invalid choice")
