
import os
import numpy as np
import tensorflow as tf
from PIL import Image
from feature_config import FEATURE_COLUMNS, IMAGE_CLASSES

MODEL_PATH = os.path.join(os.path.dirname(__file__), "full_mouth_model.h5")

class AIEngine:
    def __init__(self):
        self.model = None
        if os.path.exists(MODEL_PATH):
            try:
                self.model = tf.keras.models.load_model(MODEL_PATH)
                print("AI Model loaded successfully.")
            except Exception as e:
                print(f"Error loading AI model: {e}")
        else:
            print(f"Model file not found at {MODEL_PATH}")

    def preprocess_image(self, image_file):
        """Resizes and normalizes the image for the model."""
        img = Image.open(image_file).convert('RGB')
        img = img.resize((224, 224))
        img_array = np.array(img) / 255.0
        return np.expand_dims(img_array, axis=0)

    def predict(self, image_file, clinical_features):
        """
        clinical_features: list of number matching FEATURE_COLUMNS
        """
        if self.model is None:
            return {"error": "Model not initialized"}

        # Preprocess inputs
        img_input = self.preprocess_image(image_file)
        clinical_input = np.expand_dims(np.array(clinical_features, dtype=np.float32), axis=0)

        # Run inference
        outputs = self.model.predict([img_input, clinical_input])
        
        # Parse outputs (model.py defines 3 outputs: image_out, stage_out, prog_out)
        image_class_idx = np.argmax(outputs[0])
        stage_idx = np.argmax(outputs[1])
        prognosis_idx = np.argmax(outputs[2])

        return {
            "image_class": IMAGE_CLASSES.get(image_class_idx, "Unknown"),
            "stage": int(stage_idx),
            "prognosis": int(prognosis_idx)
        }

ai_engine = AIEngine()
