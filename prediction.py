import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import cv2
import os
from tensorflow.keras.models import load_model

# Load the CNN model
MODEL_PATH = 'leukemia_cnn_model.h5'  # ✅ Make sure this path is correct
model = load_model(MODEL_PATH)
labels = ['ALL', 'AML', 'CLL', 'CML', 'Normal']  # Update if your labels differ

# GUI Application
class LeukemiaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Leukemia Detection System")
        self.root.geometry("900x650")
        self.root.config(bg="#f0f4f8")

        self.original_img = None

        title_label = tk.Label(root, text="Leukemia Blood Cancer Detector", font=("Helvetica", 22, "bold"), fg="#1f4e79", bg="#f0f4f8")
        title_label.pack(pady=20)

        # Image Preview Frame
        self.img_frame = tk.Frame(root, bg="#e1ecf4", bd=2, relief="groove")
        self.img_frame.pack(pady=10)

        self.img_label = tk.Label(self.img_frame)
        self.img_label.pack()

        # Buttons Frame
        button_frame = tk.Frame(root, bg="#f0f4f8")
        button_frame.pack(pady=20)

        browse_btn = tk.Button(button_frame, text="📁 Browse Image", font=("Helvetica", 12), command=self.browse_image, bg="#007acc", fg="white", padx=20, pady=10, relief="raised")
        browse_btn.grid(row=0, column=0, padx=10)

        predict_btn = tk.Button(button_frame, text="🩺 Classify Leukemia", font=("Helvetica", 12), command=self.classify_image, bg="#28a745", fg="white", padx=20, pady=10, relief="raised")
        predict_btn.grid(row=0, column=1, padx=10)

        # Prediction Result
        self.result_label = tk.Label(root, text="", font=("Helvetica", 18, "bold"), bg="#f0f4f8", fg="#333")
        self.result_label.pack(pady=20)

    def browse_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.original_img = cv2.imread(file_path)
            rgb_image = cv2.cvtColor(self.original_img, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(rgb_image)
            pil_img = pil_img.resize((300, 300))
            tk_img = ImageTk.PhotoImage(pil_img)
            self.img_label.configure(image=tk_img)
            self.img_label.image = tk_img
            self.result_label.config(text="")

    def classify_image(self):
        if self.original_img is None:
            messagebox.showwarning("Warning", "⚠️ Please upload an image first.")
            return

        resized_img = cv2.resize(self.original_img, (128, 128))
        img_array = resized_img.astype('float32') / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        prediction = model.predict(img_array)
        pred_index = np.argmax(prediction)
        pred_label = labels[pred_index]
        confidence = prediction[0][pred_index] * 100

        result_text = f"🔍 Prediction: {pred_label}\n🎯 Confidence: {confidence:.2f}%"

        self.result_label.config(
            text=result_text,
            fg="#28a745" if confidence > 75 else "#ff8800" if confidence > 50 else "#dc3545"
        )

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = LeukemiaApp(root)
    root.mainloop()
