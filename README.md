# Task 02 – Pixel Manipulation for Image Encryption


## Description:-

This project demonstrates image encryption and decryption using pixel manipulation.
Each pixel of the image is encrypted by modifying its RGB values using a secret key.
The same key is used again to decrypt the image and restore the original image.

## Technologies Used:-

- Python
- Pillow (PIL) Library

## Project Structure:-

Task-02_Image_Encryption/
│
├── input.jpeg
├── encrypted.png
├── decrypted.png
├── image_encrypt.py
└── README.md

## Working:-

- The input image is loaded using Python
- RGB values of each pixel are read
- XOR operation with a secret key is applied for encryption
- Encrypted image is generated
- Same XOR operation is used to decrypt the image

## How to Run:-

1. Install Pillow library:
   pip install pillow
2. Run the program:
   python image_encrypt.py

## Output:-

- Encrypted image: unreadable/distorted image
- Decrypted image: original image restored

## Conclusion:-

This task shows a simple and effective way to secure images using pixel manipulation
while ensuring lossless decryption.


