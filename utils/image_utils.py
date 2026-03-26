from PIL import Image

def load_image(uploaded_file):

    image = Image.open(uploaded_file)

    # resize for faster inference
    image = image.resize((384, 384))

    return image