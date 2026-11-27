
import os
import subprocess
import filecmp

# Work with files in the same folder as the Python script
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def hide_file():
    # Select the original image and the secret file
    image_file = "original_image.jpg"
    secret_file = "secret_message.txt"
    output_file = "stego_image.jpg"
    if not os.path.exists(image_file) or not os.path.exists(secret_file):
        print("Error: The original image or secret file is missing.")
        return

    # Hide the secret file inside a new image
    result = subprocess.run([
        "steghide", "embed",
        "-cf", image_file,
        "-ef", secret_file,
        "-sf", output_file,
        "-f"
    ])

    if result.returncode == 0:
        print("Success: The secret file was hidden in", output_file)
    else:
        print("The hiding process did not finish successfully.")


def extract_file():
    # Select the image with hidden data
    hidden_image = "stego_image.jpg"
    recovered_file = "extracted_message.txt"

    if not os.path.exists(hidden_image):
        print("Error: The hidden image was not found.")
        return

    # Extract the secret file from the image
    result = subprocess.run([
        "steghide", "extract",
        "-sf", hidden_image,
        "-xf", recovered_file,
        "-f"
    ])

    if result.returncode == 0:
        print("Success: The hidden file was extracted as", recovered_file)
    else:
        print("The extraction process did not finish successfully.")


def check_files():
    # Compare the original and extracted files
    original_file = "secret_message.txt"
    recovered_file = "extracted_message.txt"

    if not os.path.exists(original_file) or not os.path.exists(recovered_file):
        print("Error: One of the text files is missing.")
        return

    if filecmp.cmp(original_file, recovered_file, shallow=False):
        print("SUCCESS: Files are identical")
    else:
        print("The files are different.")


# Show the menu until the user chooses to exit
while True:
    print("\n--- Steganography Project ---")
    print("1. Hide a file")
    print("2. Extract a file")
    print("3. Check the files")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        hide_file()
    elif choice == "2":
        extract_file()
    elif choice == "3":
        check_files()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Please choose a number from 1 to 4.")
