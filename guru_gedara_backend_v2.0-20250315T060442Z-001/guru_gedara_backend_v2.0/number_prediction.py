import tensorflow as tf
from PIL import Image
import cv2
import numpy as np
from app_utils import deleteFile, uploadPath, resizedPath

model_number = tf.keras.models.load_model('models/handwritten_digits.model')

uploadImgPath = uploadPath + '/number.png'
resizedImgPath = resizedPath + '/number.png'

def predictNumberGet():
    img = Image.open(uploadImgPath)

    # Remove alpha channel if it exists
    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        img = img.convert('RGB')

    # Resize the image with anti-aliasing to minimize quality loss
    resized_image = img.resize((28, 28), Image.LANCZOS)

    # Save the resized and padded image
    resized_image.save(resizedImgPath)

    img = cv2.imread(resizedImgPath)

    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    img = np.invert(np.array([img]))

    
    # Perform prediction using your model
    prediction = model_number.predict(img)

    pred_out = np.argmax(prediction)

    deleteFile(uploadImgPath)
    deleteFile(resizedImgPath)

    print(str(pred_out))
    return pred_out