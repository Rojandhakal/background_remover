from rembg import remove
from PIL import Image

#Ask user for input image path
input_path = input("Enter the path of the image file: ")

#Open the image 
inp=Image.open(input_path)
inp.show() # Display the original image

#Remove the background
output = remove(inp)

#Save the output image
output_path = "output.png"
output.save(output_path)
print("Background removed and saved to", output_path)

#Show the output image
output.show()  # Display the image with background removed