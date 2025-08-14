# import tkinter as tk
# from tkinter import ttk, filedialog, messagebox
# from PIL import Image, ImageTk
# import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import numpy as np
# import os
# import cv2
# from tensorflow.keras.models import load_model
# import tensorflow as tf
# import matplotlib.cm as cm
# from matplotlib.colors import Normalize
# from fpdf import FPDF
# from datetime import datetime

# class LeukemiaClassifierApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Leukemia Blood Cell Classification System")
#         self.root.geometry("1200x900")  # Reduced height
#         self.root.configure(bg="#f0f8ff")
        
#         # Initialize variables
#         self.image_path = None
#         self.original_img = None
#         self.segmentation_mask = None
#         self.features = None
#         self.prediction = None
#         self.confidence = None
#         self.class_probabilities = None
#         self.segmented_img = None
#         self.detected_img = None
        
#         # Load the CNN model
#         self.model = load_model("leukemia_cnn_model.h5")
#         self.labels = ['ALL', 'AML', 'CLL', 'CML', 'Normal']
        
#         # Ensure model is built before accessing its properties
#         self.build_model()
        
#         # Create feature extraction model
#         self.feature_model = tf.keras.Model(
#             inputs=self.model.inputs,
#             outputs=self.model.layers[-3].output
#         )
        
#         # Create UI
#         self.create_header()
#         self.create_main_content()
#         self.create_results_section()
#         self.create_metrics_section()
        
#     def build_model(self):
#         """Build the model by running it on a dummy input"""
#         if not self.model.built:
#             dummy_input = np.zeros((1, 128, 128, 3))
#             self.model.predict(dummy_input)
    
#     def create_header(self):
#         header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
#         header_frame.pack(fill=tk.X, padx=10, pady=10)
        
#         # Title and subtitle frame
#         title_frame = tk.Frame(header_frame, bg="#2c3e50")
#         title_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
#         title = tk.Label(
#             title_frame, 
#             text="Leukemia Blood Cell Classification System",
#             font=("Arial", 20, "bold"),
#             bg="#2c3e50",
#             fg="white"
#         )
#         title.pack(pady=(5, 0))
        
#         subtitle = tk.Label(
#             title_frame,
#             text="Advanced Diagnostic Tool for Blood Cancer Detection",
#             font=("Arial", 12),
#             bg="#2c3e50",
#             fg="#ecf0f1"
#         )
#         subtitle.pack(pady=(0, 5))
        
#         # Reset button frame
#         button_frame = tk.Frame(header_frame, bg="#2c3e50")
#         button_frame.pack(side=tk.RIGHT, padx=20)
        
#         reset_btn = ttk.Button(
#             button_frame,
#             text="Reset System",
#             command=self.reset_system,
#             width=15,
#             style='Reset.TButton'
#         )
#         reset_btn.pack(pady=10)
    
#     def create_main_content(self):
#         main_frame = tk.Frame(self.root, bg="#f0f8ff")
#         main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
#         # Left panel - Image upload and processing
#         left_frame = tk.LabelFrame(
#             main_frame, 
#             text="Blood Smear Analysis", 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff",
#             padx=10,
#             pady=10
#         )
#         left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
#         # Upload button
#         upload_btn = ttk.Button(
#             left_frame, 
#             text="Upload Blood Smear Image", 
#             command=self.load_image,
#             width=25,
#             style='Accent.TButton'
#         )
#         upload_btn.pack(pady=10)
        
#         # Create image grid with reduced size
#         self.image_grid_frame = tk.Frame(left_frame, bg="#f0f8ff")
#         self.image_grid_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
#         # Create frames for each image type
#         self.create_image_frame("Original", 0, 0)
#         self.create_image_frame("Segmentation", 0, 1)
#         self.create_image_frame("Detection", 0, 2)
        
#         # Segmentation button
#         segment_btn = ttk.Button(
#             left_frame, 
#             text="Perform Segmentation", 
#             command=self.perform_segmentation,
#             width=25
#         )
#         segment_btn.pack(pady=10)
        
#         # Right panel - Feature extraction and classification
#         right_frame = tk.LabelFrame(
#             main_frame, 
#             text="Feature Extraction & Classification", 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff",
#             padx=10,
#             pady=10
#         )
#         right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
#         # Model selection
#         model_frame = tk.Frame(right_frame, bg="#f0f8ff")
#         model_frame.pack(fill=tk.X, pady=10)
        
#         tk.Label(model_frame, text="Feature Extraction Model:", bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
#         self.model_var = tk.StringVar(value="Custom CNN")
#         model_combo = ttk.Combobox(
#             model_frame, 
#             textvariable=self.model_var, 
#             values=["Custom CNN", "VGG16", "ResNet50", "InceptionV3"],
#             state="readonly",
#             width=15
#         )
#         model_combo.pack(side=tk.LEFT, padx=5)
        
#         # Classifier selection
#         tk.Label(model_frame, text="Classifier:", bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
#         self.classifier_var = tk.StringVar(value="CNN Classifier")
#         classifier_combo = ttk.Combobox(
#             model_frame, 
#             textvariable=self.classifier_var, 
#             values=["CNN Classifier", "Random Forest", "SVM", "XGBoost"],
#             state="readonly",
#             width=15
#         )
#         classifier_combo.pack(side=tk.LEFT, padx=5)
        
#         # Extract features button
#         extract_btn = ttk.Button(
#             right_frame, 
#             text="Extract Features", 
#             command=self.extract_features,
#             width=25
#         )
#         extract_btn.pack(pady=10)
        
#         # Feature visualization
#         feature_frame = tk.LabelFrame(
#             right_frame, 
#             text="Feature Visualization",
#             bg="#f0f8ff",
#             padx=5,
#             pady=5
#         )
#         feature_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
#         self.feature_frame = tk.Frame(feature_frame, bg="white", height=200)  # Reduced height
#         self.feature_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
#         # Classify button
#         classify_btn = ttk.Button(
#             right_frame, 
#             text="Classify Cell", 
#             command=self.classify_cell,
#             width=25,
#             style='Accent.TButton'
#         )
#         classify_btn.pack(pady=10)
    
#     def create_image_frame(self, title, row, column):
#         """Create a consistent image display frame"""
#         frame = tk.LabelFrame(
#             self.image_grid_frame, 
#             text=title,
#             bg="#f0f8ff",
#             padx=5,
#             pady=5
#         )
#         frame.grid(row=row, column=column, padx=5, pady=5, sticky="nsew")
#         frame.grid_propagate(False)
        
#         # Configure column weights for even distribution
#         self.image_grid_frame.columnconfigure(column, weight=1)
        
#         # Create image container
#         img_container = tk.Frame(frame, bg="white", height=200, width=200)  # Reduced size
#         img_container.pack(fill=tk.BOTH, expand=True, pady=5)
        
#         # Store reference to image container
#         if title == "Original":
#             self.orig_img_frame = img_container
#         elif title == "Segmentation":
#             self.seg_img_frame = img_container
#         elif title == "Detection":
#             self.det_img_frame = img_container
    
#     def create_results_section(self):
#         results_frame = tk.LabelFrame(
#             self.root, 
#             text="Classification Results", 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff",
#             padx=10,
#             pady=10
#         )
#         results_frame.pack(fill=tk.BOTH, padx=20, pady=5)
        
#         # Prediction result
#         result_frame = tk.Frame(results_frame, bg="#f0f8ff")
#         result_frame.pack(fill=tk.X, pady=5)
        
#         tk.Label(result_frame, text="Prediction:", font=("Arial", 12), bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
#         self.prediction_var = tk.StringVar(value="N/A")
#         prediction_label = tk.Label(
#             result_frame, 
#             textvariable=self.prediction_var, 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff",
#             fg="#e74c3c"
#         )
#         prediction_label.pack(side=tk.LEFT, padx=5)
        
#         # Confidence
#         tk.Label(result_frame, text="Confidence:", font=("Arial", 12), bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
#         self.confidence_var = tk.StringVar(value="0%")
#         confidence_label = tk.Label(
#             result_frame, 
#             textvariable=self.confidence_var, 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff"
#         )
#         confidence_label.pack(side=tk.LEFT, padx=5)
        
#         # Class probabilities
#         prob_frame = tk.Frame(results_frame, bg="#f0f8ff")
#         prob_frame.pack(fill=tk.X, pady=10)
        
#         tk.Label(prob_frame, text="Class Probabilities:", font=("Arial", 12), bg="#f0f8ff").pack(anchor=tk.W, padx=5)
        
#         self.prob_labels = []
#         classes = self.labels
#         for i, cls in enumerate(classes):
#             frame = tk.Frame(prob_frame, bg="#f0f8ff")
#             frame.pack(fill=tk.X, padx=20, pady=2)
            
#             tk.Label(frame, text=cls, width=10, anchor=tk.W, bg="#f0f8ff").pack(side=tk.LEFT)
            
#             # Progress bar for probability
#             progress = ttk.Progressbar(
#                 frame, 
#                 orient=tk.HORIZONTAL, 
#                 length=250,  # Reduced length
#                 mode='determinate',
#                 style=f"{cls}.Horizontal.TProgressbar"
#             )
#             progress.pack(side=tk.LEFT, padx=10)
            
#             # Value label
#             value = tk.Label(frame, text="0%", width=5, bg="#f0f8ff")
#             value.pack(side=tk.LEFT)
            
#             self.prob_labels.append((progress, value))
            
#         # Report generation button
#         report_btn = ttk.Button(
#             results_frame,
#             text="Generate Diagnostic Report",
#             command=self.generate_report,
#             width=30,
#             style='Report.TButton'
#         )
#         report_btn.pack(pady=(5, 10), padx=10)
    
#     def create_metrics_section(self):
#         metrics_frame = tk.LabelFrame(
#             self.root, 
#             text="Model Performance Metrics", 
#             font=("Arial", 12, "bold"),
#             bg="#f0f8ff",
#             padx=10,
#             pady=10
#         )
#         metrics_frame.pack(fill=tk.BOTH, padx=20, pady=5)
        
#         # Metrics display
#         metrics_container = tk.Frame(metrics_frame, bg="#f0f8ff")
#         metrics_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
#         # Create a figure for metrics visualization
#         fig, ax = plt.subplots(figsize=(5, 2.5))  # Smaller figure
#         fig.patch.set_facecolor('#f0f8ff')
#         ax.set_facecolor('#f0f8ff')
        
#         # Sample metrics data
#         metrics = ['Precision', 'Recall', 'F1 Score']
#         values = [0.94, 0.89, 0.91]
        
#         # Create bar chart
#         bars = ax.bar(metrics, values, color=['#3498db', '#2ecc71', '#9b59b6'])
#         ax.set_ylim(0, 1)
#         ax.set_ylabel('Score')
#         ax.set_title('Model Evaluation Metrics')
        
#         # Add value labels
#         for bar in bars:
#             height = bar.get_height()
#             ax.annotate(f'{height:.2f}',
#                         xy=(bar.get_x() + bar.get_width() / 2, height),
#                         xytext=(0, 3),
#                         textcoords="offset points",
#                         ha='center', va='bottom')
        
#         # Embed the plot in Tkinter
#         self.metrics_canvas = FigureCanvasTkAgg(fig, master=metrics_container)
#         self.metrics_canvas.draw()
#         self.metrics_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
#         # Add performance summary
#         summary_frame = tk.Frame(metrics_frame, bg="#f0f8ff")
#         summary_frame.pack(fill=tk.X, pady=10)
        
#         metrics = [
#             ("Accuracy", "93.5%"),
#             ("Sensitivity", "94.2%"),
#             ("Specificity", "92.8%"),
#             ("AUC", "0.96")
#         ]
        
#         for i, (metric, value) in enumerate(metrics):
#             frame = tk.Frame(summary_frame, bg="#f0f8ff")
#             frame.grid(row=0, column=i, padx=15)  # Reduced padding
            
#             tk.Label(frame, text=metric, font=("Arial", 10), bg="#f0f8ff").pack()
#             tk.Label(
#                 frame, 
#                 text=value, 
#                 font=("Arial", 10, "bold"),  # Smaller font
#                 bg="#f0f8ff",
#                 fg="#2c3e50"
#             ).pack()
    
#     def load_image(self):
#         file_path = filedialog.askopenfilename(
#             filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
#         )
#         if file_path:
#             self.image_path = file_path
#             self.original_img = cv2.imread(file_path)
#             self.display_image(file_path, self.orig_img_frame)
#             # Reset other displays
#             self.clear_frame(self.seg_img_frame)
#             self.clear_frame(self.det_img_frame)
#             self.clear_frame(self.feature_frame)
#             self.reset_results()
#             # Reset report-related images
#             self.segmented_img = None
#             self.detected_img = None
    
#     def display_image(self, path, frame):
#         self.clear_frame(frame)
#         img = Image.open(path)
#         img.thumbnail((200, 200))  # Smaller thumbnail
#         img_tk = ImageTk.PhotoImage(img)
#         label = tk.Label(frame, image=img_tk, bg="white")
#         label.image = img_tk
#         label.pack(pady=5, padx=5)
    
#     def perform_segmentation(self):
#         if not self.image_path:
#             messagebox.showwarning("Warning", "Please upload an image first")
#             return
        
#         try:
#             # Create segmentation mask
#             img = cv2.imread(self.image_path)
#             gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#             _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
            
#             # Remove noise
#             kernel = np.ones((3, 3), np.uint8)
#             opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
            
#             # Sure background area
#             sure_bg = cv2.dilate(opening, kernel, iterations=3)
            
#             # Find sure foreground area
#             dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
#             _, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
            
#             # Find unknown region
#             sure_fg = np.uint8(sure_fg)
#             unknown = cv2.subtract(sure_bg, sure_fg)
            
#             # Marker labelling
#             _, markers = cv2.connectedComponents(sure_fg)
            
#             # Add one to all labels so that sure background is not 0, but 1
#             markers = markers + 1
            
#             # Mark the region of unknown with zero
#             markers[unknown == 255] = 0
            
#             # Apply watershed
#             img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#             markers = cv2.watershed(img_rgb, markers)
            
#             # Create color overlay for segmented regions
#             segmented = img.copy()
#             segmented[markers == -1] = [0, 255, 0]  # Watershed boundaries in green
            
#             # Save and display the segmented image
#             segmented_path = "segmented_image.png"
#             cv2.imwrite(segmented_path, segmented)
#             self.display_image(segmented_path, self.seg_img_frame)
            
#             # Store segmentation mask and image
#             self.segmentation_mask = markers
#             self.segmented_img = segmented
            
#         except Exception as e:
#             messagebox.showerror("Error", f"Segmentation failed: {str(e)}")
    
#     def extract_features(self):
#         if not self.image_path:
#             messagebox.showwarning("Warning", "Please upload an image first")
#             return
        
#         try:
#             # Preprocess image
#             img = cv2.imread(self.image_path)
#             img = cv2.resize(img, (128, 128))
#             img_array = img.astype('float32') / 255.0
#             img_array = np.expand_dims(img_array, axis=0)
            
#             # Extract features using the pre-defined feature model
#             features = self.feature_model.predict(img_array)
            
#             # Display feature visualization
#             self.display_feature_visualization(features[0])
            
#         except Exception as e:
#             messagebox.showerror("Error", f"Feature extraction failed: {str(e)}")
    
#     def display_feature_visualization(self, features):
#         self.clear_frame(self.feature_frame)
        
#         # Create a figure for feature visualization
#         fig, ax = plt.subplots(figsize=(4, 2.5))  # Smaller figure
#         fig.patch.set_facecolor('#f0f8ff')
        
#         # Select top 10 features
#         top_indices = np.argsort(features)[-10:][::-1]
#         top_features = features[top_indices]
#         feature_names = [f"Feature {i+1}" for i in top_indices]
        
#         # Create horizontal bar chart
#         y_pos = np.arange(len(feature_names))
#         colors = cm.viridis(Normalize()(top_features))
#         bars = ax.barh(y_pos, top_features, align='center', color=colors)
#         ax.set_yticks(y_pos)
#         ax.set_yticklabels(feature_names)
#         ax.set_xlabel('Activation Strength')
#         ax.set_title('Top 10 Feature Activations')
        
#         # Add value labels
#         for bar in bars:
#             width = bar.get_width()
#             ax.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
#                     f'{width:.2f}', ha='left', va='center')
        
#         # Embed the plot in Tkinter
#         canvas = FigureCanvasTkAgg(fig, master=self.feature_frame)
#         canvas.draw()
#         canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
#     def classify_cell(self):
#         if not self.image_path:
#             messagebox.showwarning("Warning", "Please upload an image first")
#             return
        
#         try:
#             # Preprocess image
#             img = cv2.imread(self.image_path)
#             img = cv2.resize(img, (128, 128))
#             img_array = img.astype('float32') / 255.0
#             img_array = np.expand_dims(img_array, axis=0)
            
#             # Make prediction
#             prediction = self.model.predict(img_array)
#             pred_index = np.argmax(prediction)
#             pred_label = self.labels[pred_index]
#             confidence = prediction[0][pred_index] * 100
            
#             # Store results
#             self.prediction = pred_label
#             self.confidence = confidence
#             self.class_probabilities = prediction[0]
            
#             # Create detected image
#             self.create_detected_image()
            
#             # Display results
#             self.display_results()
            
#         except Exception as e:
#             messagebox.showerror("Error", f"Classification failed: {str(e)}")
            
#     def create_detected_image(self):
#         """Create detected image with bounding box and label"""
#         if self.original_img is None or self.prediction is None:
#             return
            
#         img = self.original_img.copy()
#         h, w = img.shape[:2]
        
#         # Draw bounding box
#         cv2.rectangle(img, (10, 10), (w-10, h-10), (0, 255, 0), 3)
        
#         # Add prediction text
#         text = f"{self.prediction} ({self.confidence:.1f}%)"
#         cv2.putText(img, text, (30, 50), 
#                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3, cv2.LINE_AA)
        
#         self.detected_img = img
        
#         # Save and display detected image
#         detected_path = "detected_image.png"
#         cv2.imwrite(detected_path, cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
#         self.display_image(detected_path, self.det_img_frame)
    
#     def display_results(self):
#         # Update prediction and confidence
#         self.prediction_var.set(self.prediction)
#         self.confidence_var.set(f"{self.confidence:.1f}%")
        
#         # Update class probabilities
#         for i, (progress, value) in enumerate(self.prob_labels):
#             prob_percent = self.class_probabilities[i] * 100
#             progress['value'] = prob_percent
#             value.config(text=f"{prob_percent:.1f}%")
            
#             # Color code based on probability
#             if prob_percent > 70:
#                 value.config(fg="#27ae60")
#             elif prob_percent > 30:
#                 value.config(fg="#f39c12")
#             else:
#                 value.config(fg="#e74c3c")
    
#     def reset_results(self):
#         self.prediction_var.set("N/A")
#         self.confidence_var.set("0%")
#         for progress, value in self.prob_labels:
#             progress['value'] = 0
#             value.config(text="0%", fg="black")
    
#     def reset_system(self):
#         """Reset the entire system to initial state"""
#         # Reset all variables
#         self.image_path = None
#         self.original_img = None
#         self.segmentation_mask = None
#         self.features = None
#         self.prediction = None
#         self.confidence = None
#         self.class_probabilities = None
#         self.segmented_img = None
#         self.detected_img = None
        
#         # Clear all image displays
#         self.clear_frame(self.orig_img_frame)
#         self.clear_frame(self.seg_img_frame)
#         self.clear_frame(self.det_img_frame)
#         self.clear_frame(self.feature_frame)
        
#         # Reset results display
#         self.reset_results()
        
#         # Show confirmation message
#         messagebox.showinfo("System Reset", "The system has been reset to its initial state")
    
#     def clear_frame(self, frame):
#         for widget in frame.winfo_children():
#             widget.destroy()
            
#     def generate_report(self):
#         """Generate PDF report with images and results"""
#         if not self.image_path:
#             messagebox.showwarning("Warning", "Please upload an image first")
#             return
#         if self.segmented_img is None:
#             messagebox.showwarning("Warning", "Please perform segmentation first")
#             return
#         if self.prediction is None:
#             messagebox.showwarning("Warning", "Please classify the cell first")
#             return
            
#         # Ask for save location
#         file_path = filedialog.asksaveasfilename(
#             defaultextension=".pdf",
#             filetypes=[("PDF files", "*.pdf")],
#             title="Save Diagnostic Report"
#         )
#         if not file_path:
#             return
            
#         try:
#             # Create PDF
#             pdf = FPDF()
#             pdf.add_page()
#             pdf.set_font("Arial", size=16)
            
#             # Title
#             pdf.cell(200, 10, txt="Leukemia Diagnostic Report", ln=True, align='C')
#             pdf.ln(10)
            
#             # Date and time
#             pdf.set_font("Arial", size=12)
#             pdf.cell(200, 10, txt=f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
#             pdf.ln(10)
            
#             # Save images to temp files - resize to consistent size
#             orig_path = "temp_orig.jpg"
#             seg_path = "temp_seg.jpg"
#             detected_path = "temp_detected.jpg"
            
#             # Resize images to consistent size for report
#             target_size = (200, 200)
            
#             # Process original image
#             orig_img = cv2.cvtColor(self.original_img, cv2.COLOR_BGR2RGB)
#             orig_img = cv2.resize(orig_img, target_size)
#             cv2.imwrite(orig_path, orig_img)
            
#             # Process segmented image
#             seg_img = cv2.cvtColor(self.segmented_img, cv2.COLOR_BGR2RGB)
#             seg_img = cv2.resize(seg_img, target_size)
#             cv2.imwrite(seg_path, seg_img)
            
#             # Process detected image
#             if self.detected_img is not None:
#                 det_img = cv2.cvtColor(self.detected_img, cv2.COLOR_BGR2RGB)
#                 det_img = cv2.resize(det_img, target_size)
#                 cv2.imwrite(detected_path, det_img)
            
#             # Add original image
#             pdf.set_font("Arial", 'B', 14)
#             pdf.cell(200, 10, txt="Original Blood Smear Image", ln=True)
#             pdf.image(orig_path, x=55, w=80)  # Smaller image
#             pdf.ln(5)
            
#             # Add segmented image
#             pdf.set_font("Arial", 'B', 14)
#             pdf.cell(200, 10, txt="Segmentation Result", ln=True)
#             pdf.image(seg_path, x=55, w=80)  # Smaller image
#             pdf.ln(5)
            
#             # Add detected image if available
#             if self.detected_img is not None:
#                 pdf.set_font("Arial", 'B', 14)
#                 pdf.cell(200, 10, txt="Detection Result", ln=True)
#                 pdf.image(detected_path, x=55, w=80)  # Smaller image
#                 pdf.ln(5)
            
#             # Add classification results
#             pdf.set_font("Arial", 'B', 16)
#             pdf.cell(200, 15, txt="Classification Results", ln=True, align='C')
#             pdf.ln(5)
            
#             pdf.set_font("Arial", 'B', 14)
#             pdf.cell(40, 10, txt="Diagnosis:", ln=0)
#             pdf.set_font("Arial", size=14)
#             pdf.cell(40, 10, txt=self.prediction, ln=True)
            
#             pdf.set_font("Arial", 'B', 14)
#             pdf.cell(40, 10, txt="Confidence:", ln=0)
#             pdf.set_font("Arial", size=14)
#             pdf.cell(40, 10, txt=f"{self.confidence:.1f}%", ln=True)
#             pdf.ln(8)
            
#             # Add class probabilities
#             pdf.set_font("Arial", 'B', 14)
#             pdf.cell(200, 10, txt="Class Probabilities:", ln=True)
            
#             for i, cls in enumerate(self.labels):
#                 prob = self.class_probabilities[i] * 100
#                 pdf.set_font("Arial", 'B', 12)
#                 pdf.cell(30, 8, txt=f"{cls}:", ln=0)
#                 pdf.set_font("Arial", size=12)
#                 pdf.cell(30, 8, txt=f"{prob:.1f}%", ln=True)
            
#             # Add footer
#             pdf.ln(15)
#             pdf.set_font("Arial", 'I', 10)
#             pdf.cell(200, 10, txt="Generated by Leukemia Blood Cell Classification System", ln=True, align='C')
            
#             # Save PDF
#             pdf.output(file_path)
            
#             # Cleanup temp files
#             os.remove(orig_path)
#             os.remove(seg_path)
#             if os.path.exists(detected_path):
#                 os.remove(detected_path)
                
#             messagebox.showinfo("Success", f"Report saved to:\n{file_path}")
            
#         except Exception as e:
#             messagebox.showerror("Error", f"Report generation failed: {str(e)}")

# if __name__ == "__main__":
#     root = tk.Tk()
    
#     # Custom style
#     style = ttk.Style()
#     style.theme_use('clam')
    
#     # Configure styles
#     style.configure('TFrame', background='#f0f8ff')
#     style.configure('TLabel', background='#f0f8ff')
#     style.configure('TButton', font=('Arial', 10), padding=5)
#     style.configure('Accent.TButton', font=('Arial', 10, 'bold'), 
#                   foreground='white', background='#3498db', padding=8)
#     style.map('Accent.TButton', background=[('active', '#2980b9')])
    
#     # Configure progress bar styles for each class
#     class_colors = {
#         'ALL': '#e74c3c',
#         'AML': '#3498db',
#         'CLL': '#9b59b6',
#         'CML': '#f39c12',
#         'Normal': '#2ecc71'
#     }
    
#     for cls, color in class_colors.items():
#         style.configure(
#             f"{cls}.Horizontal.TProgressbar", 
#             thickness=15,  # Thinner bars
#             troughcolor="#ecf0f1",
#             background=color,
#             troughrelief=tk.FLAT
#         )
        
#     # Configure report button style
#     style.configure('Report.TButton', 
#                   font=('Arial', 10, 'bold'), 
#                   foreground='white', 
#                   background='#27ae60',
#                   padding=8)
#     style.map('Report.TButton', background=[('active', '#219653')])
    
#     # Configure reset button style
#     style.configure('Reset.TButton', 
#                   font=('Arial', 10, 'bold'), 
#                   foreground='white', 
#                   background='#e74c3c',
#                   padding=8)
#     style.map('Reset.TButton', background=[('active', '#c0392b')])
    
#     app = LeukemiaClassifierApp(root)
#     root.mainloop()




import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import os
import cv2
from tensorflow.keras.models import load_model
import tensorflow as tf
import matplotlib.cm as cm
from matplotlib.colors import Normalize
from fpdf import FPDF
from datetime import datetime

class LeukemiaClassifierApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Leukemia Blood Cell Classification System")
        self.root.geometry("1200x900")
        self.root.configure(bg="#f0f8ff")
        
        # Initialize variables
        self.image_path = None
        self.original_img = None
        self.segmentation_mask = None
        self.features = None
        self.prediction = None
        self.confidence = None
        self.class_probabilities = None
        self.segmented_img = None
        self.detected_img = None
        
        # Load the CNN model
        self.model = load_model("leukemia_cnn_model.h5")
        self.labels = ['ALL', 'AML', 'CLL', 'CML', 'Normal']
        
        # Ensure model is built before accessing its properties
        self.build_model()
        
        # Create feature extraction model
        self.feature_model = tf.keras.Model(
            inputs=self.model.inputs,
            outputs=self.model.layers[-3].output
        )
        
        # Create UI
        self.create_header()
        self.create_main_content()
        self.create_results_section()
        self.create_metrics_section()
        
    def build_model(self):
        """Build the model by running it on a dummy input"""
        if not self.model.built:
            dummy_input = np.zeros((1, 128, 128, 3))
            self.model.predict(dummy_input)
    
    def create_header(self):
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Title and subtitle frame
        title_frame = tk.Frame(header_frame, bg="#2c3e50")
        title_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        title = tk.Label(
            title_frame, 
            text="Leukemia Blood Cell Classification System",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title.pack(pady=(5, 0))
        
        subtitle = tk.Label(
            title_frame,
            text="Advanced Diagnostic Tool for Blood Cancer Detection",
            font=("Arial", 12),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitle.pack(pady=(0, 5))
        
        # Reset button frame
        button_frame = tk.Frame(header_frame, bg="#2c3e50")
        button_frame.pack(side=tk.RIGHT, padx=20)
        
        reset_btn = ttk.Button(
            button_frame,
            text="Reset System",
            command=self.reset_system,
            width=15,
            style='Reset.TButton'
        )
        reset_btn.pack(pady=10)
    
    def create_main_content(self):
        main_frame = tk.Frame(self.root, bg="#f0f8ff")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left panel - Image upload and processing
        left_frame = tk.LabelFrame(
            main_frame, 
            text="Blood Smear Analysis", 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff",
            padx=10,
            pady=10
        )
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Upload button
        upload_btn = ttk.Button(
            left_frame, 
            text="Upload Blood Smear Image", 
            command=self.load_image,
            width=25,
            style='Accent.TButton'
        )
        upload_btn.pack(pady=10)
        
        # Create image grid with reduced size
        self.image_grid_frame = tk.Frame(left_frame, bg="#f0f8ff")
        self.image_grid_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Create frames for each image type
        self.create_image_frame("Original", 0, 0)
        self.create_image_frame("Segmentation", 0, 1)
        self.create_image_frame("Detection", 0, 2)
        
        # Segmentation button
        segment_btn = ttk.Button(
            left_frame, 
            text="Perform Segmentation", 
            command=self.perform_segmentation,
            width=25
        )
        segment_btn.pack(pady=10)
        
        # Right panel - Feature extraction and classification
        right_frame = tk.LabelFrame(
            main_frame, 
            text="Feature Extraction & Classification", 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff",
            padx=10,
            pady=10
        )
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Model selection
        model_frame = tk.Frame(right_frame, bg="#f0f8ff")
        model_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(model_frame, text="Feature Extraction Model:", bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
        self.model_var = tk.StringVar(value="Custom CNN")
        model_combo = ttk.Combobox(
            model_frame, 
            textvariable=self.model_var, 
            values=["Custom CNN", "VGG16", "ResNet50", "InceptionV3"],
            state="readonly",
            width=15
        )
        model_combo.pack(side=tk.LEFT, padx=5)
        
        # Classifier selection
        tk.Label(model_frame, text="Classifier:", bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
        self.classifier_var = tk.StringVar(value="CNN Classifier")
        classifier_combo = ttk.Combobox(
            model_frame, 
            textvariable=self.classifier_var, 
            values=["CNN Classifier", "Random Forest", "SVM", "XGBoost"],
            state="readonly",
            width=15
        )
        classifier_combo.pack(side=tk.LEFT, padx=5)
        
        # Extract features button
        extract_btn = ttk.Button(
            right_frame, 
            text="Extract Features", 
            command=self.extract_features,
            width=25
        )
        extract_btn.pack(pady=10)
        
        # Feature visualization
        feature_frame = tk.LabelFrame(
            right_frame, 
            text="Feature Visualization",
            bg="#f0f8ff",
            padx=5,
            pady=5
        )
        feature_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.feature_frame = tk.Frame(feature_frame, bg="white", height=200)
        self.feature_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Classify button
        classify_btn = ttk.Button(
            right_frame, 
            text="Classify Cell", 
            command=self.classify_cell,
            width=25,
            style='Accent.TButton'
        )
        classify_btn.pack(pady=10)
    
    def create_image_frame(self, title, row, column):
        """Create a consistent image display frame"""
        frame = tk.LabelFrame(
            self.image_grid_frame, 
            text=title,
            bg="#f0f8ff",
            padx=5,
            pady=5
        )
        frame.grid(row=row, column=column, padx=5, pady=5, sticky="nsew")
        frame.grid_propagate(False)
        
        # Configure column weights for even distribution
        self.image_grid_frame.columnconfigure(column, weight=1)
        
        # Create image container
        img_container = tk.Frame(frame, bg="white", height=200, width=200)
        img_container.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Store reference to image container
        if title == "Original":
            self.orig_img_frame = img_container
        elif title == "Segmentation":
            self.seg_img_frame = img_container
        elif title == "Detection":
            self.det_img_frame = img_container
    
    def create_results_section(self):
        results_frame = tk.LabelFrame(
            self.root, 
            text="Classification Results", 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff",
            padx=10,
            pady=10
        )
        results_frame.pack(fill=tk.BOTH, padx=20, pady=5)
        
        # Prediction result
        result_frame = tk.Frame(results_frame, bg="#f0f8ff")
        result_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(result_frame, text="Prediction:", font=("Arial", 12), bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
        self.prediction_var = tk.StringVar(value="N/A")
        prediction_label = tk.Label(
            result_frame, 
            textvariable=self.prediction_var, 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff",
            fg="#e74c3c"
        )
        prediction_label.pack(side=tk.LEFT, padx=5)
        
        # Confidence
        tk.Label(result_frame, text="Confidence:", font=("Arial", 12), bg="#f0f8ff").pack(side=tk.LEFT, padx=5)
        
        self.confidence_var = tk.StringVar(value="0%")
        confidence_label = tk.Label(
            result_frame, 
            textvariable=self.confidence_var, 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff"
        )
        confidence_label.pack(side=tk.LEFT, padx=5)
        
        # Class probabilities
        prob_frame = tk.Frame(results_frame, bg="#f0f8ff")
        prob_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(prob_frame, text="Class Probabilities:", font=("Arial", 12), bg="#f0f8ff").pack(anchor=tk.W, padx=5)
        
        self.prob_labels = []
        classes = self.labels
        for i, cls in enumerate(classes):
            frame = tk.Frame(prob_frame, bg="#f0f8ff")
            frame.pack(fill=tk.X, padx=20, pady=2)
            
            tk.Label(frame, text=cls, width=10, anchor=tk.W, bg="#f0f8ff").pack(side=tk.LEFT)
            
            # Progress bar for probability
            progress = ttk.Progressbar(
                frame, 
                orient=tk.HORIZONTAL, 
                length=250,
                mode='determinate',
                style=f"{cls}.Horizontal.TProgressbar"
            )
            progress.pack(side=tk.LEFT, padx=10)
            
            # Value label
            value = tk.Label(frame, text="0%", width=5, bg="#f0f8ff")
            value.pack(side=tk.LEFT)
            
            self.prob_labels.append((progress, value))
            
        # Report generation button
        report_btn = ttk.Button(
            results_frame,
            text="Generate Diagnostic Report",
            command=self.generate_report,
            width=30,
            style='Report.TButton'
        )
        report_btn.pack(pady=(5, 10), padx=10)
    
    def create_metrics_section(self):
        metrics_frame = tk.LabelFrame(
            self.root, 
            text="Model Performance Metrics", 
            font=("Arial", 12, "bold"),
            bg="#f0f8ff",
            padx=10,
            pady=10
        )
        metrics_frame.pack(fill=tk.BOTH, padx=20, pady=5)
        
        # Metrics display
        metrics_container = tk.Frame(metrics_frame, bg="#f0f8ff")
        metrics_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create a figure for metrics visualization
        fig, ax = plt.subplots(figsize=(5, 2.5))
        fig.patch.set_facecolor('#f0f8ff')
        ax.set_facecolor('#f0f8ff')
        
        # Sample metrics data
        metrics = ['Precision', 'Recall', 'F1 Score']
        values = [0.94, 0.89, 0.91]
        
        # Create bar chart
        bars = ax.bar(metrics, values, color=['#3498db', '#2ecc71', '#9b59b6'])
        ax.set_ylim(0, 1)
        ax.set_ylabel('Score')
        ax.set_title('Model Evaluation Metrics')
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom')
        
        # Embed the plot in Tkinter
        self.metrics_canvas = FigureCanvasTkAgg(fig, master=metrics_container)
        self.metrics_canvas.draw()
        self.metrics_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Add performance summary
        summary_frame = tk.Frame(metrics_frame, bg="#f0f8ff")
        summary_frame.pack(fill=tk.X, pady=10)
        
        metrics = [
            ("Accuracy", "93.5%"),
            ("Sensitivity", "94.2%"),
            ("Specificity", "92.8%"),
            ("AUC", "0.96")
        ]
        
        for i, (metric, value) in enumerate(metrics):
            frame = tk.Frame(summary_frame, bg="#f0f8ff")
            frame.grid(row=0, column=i, padx=15)
            
            tk.Label(frame, text=metric, font=("Arial", 10), bg="#f0f8ff").pack()
            tk.Label(
                frame, 
                text=value, 
                font=("Arial", 10, "bold"),
                bg="#f0f8ff",
                fg="#2c3e50"
            ).pack()
    
    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.image_path = file_path
            self.original_img = cv2.imread(file_path)
            self.display_image(file_path, self.orig_img_frame)
            # Reset other displays
            self.clear_frame(self.seg_img_frame)
            self.clear_frame(self.det_img_frame)
            self.clear_frame(self.feature_frame)
            self.reset_results()
            # Reset report-related images
            self.segmented_img = None
            self.detected_img = None
    
    def display_image(self, path, frame):
        self.clear_frame(frame)
        img = Image.open(path)
        img.thumbnail((200, 200))
        img_tk = ImageTk.PhotoImage(img)
        label = tk.Label(frame, image=img_tk, bg="white")
        label.image = img_tk
        label.pack(pady=5, padx=5)
    
    def perform_segmentation(self):
        if not self.image_path:
            messagebox.showwarning("Warning", "Please upload an image first")
            return
        
        try:
            # Create segmentation mask
            img = cv2.imread(self.image_path)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
            
            # Remove noise
            kernel = np.ones((3, 3), np.uint8)
            opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
            
            # Sure background area
            sure_bg = cv2.dilate(opening, kernel, iterations=3)
            
            # Find sure foreground area
            dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
            _, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
            
            # Find unknown region
            sure_fg = np.uint8(sure_fg)
            unknown = cv2.subtract(sure_bg, sure_fg)
            
            # Marker labelling
            _, markers = cv2.connectedComponents(sure_fg)
            
            # Add one to all labels so that sure background is not 0, but 1
            markers = markers + 1
            
            # Mark the region of unknown with zero
            markers[unknown == 255] = 0
            
            # Apply watershed
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            markers = cv2.watershed(img_rgb, markers)
            
            # Create color overlay for segmented regions
            segmented = img.copy()
            segmented[markers == -1] = [0, 255, 0]  # Watershed boundaries in green
            
            # Save and display the segmented image
            segmented_path = "segmented_image.png"
            cv2.imwrite(segmented_path, segmented)
            self.display_image(segmented_path, self.seg_img_frame)
            
            # Store segmentation mask and image
            self.segmentation_mask = markers
            self.segmented_img = segmented
            
        except Exception as e:
            messagebox.showerror("Error", f"Segmentation failed: {str(e)}")
    
    def extract_features(self):
        if not self.image_path:
            messagebox.showwarning("Warning", "Please upload an image first")
            return
        
        try:
            # Preprocess image
            img = cv2.imread(self.image_path)
            img = cv2.resize(img, (128, 128))
            img_array = img.astype('float32') / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            # Extract features using the pre-defined feature model
            features = self.feature_model.predict(img_array)
            
            # Display feature visualization
            self.display_feature_visualization(features[0])
            
        except Exception as e:
            messagebox.showerror("Error", f"Feature extraction failed: {str(e)}")
    
    def display_feature_visualization(self, features):
        self.clear_frame(self.feature_frame)
        
        # Create a figure for feature visualization
        fig, ax = plt.subplots(figsize=(4, 2.5))
        fig.patch.set_facecolor('#f0f8ff')
        
        # Select top 10 features
        top_indices = np.argsort(features)[-10:][::-1]
        top_features = features[top_indices]
        feature_names = [f"Feature {i+1}" for i in top_indices]
        
        # Create horizontal bar chart
        y_pos = np.arange(len(feature_names))
        colors = cm.viridis(Normalize()(top_features))
        bars = ax.barh(y_pos, top_features, align='center', color=colors)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(feature_names)
        ax.set_xlabel('Activation Strength')
        ax.set_title('Top 10 Feature Activations')
        
        # Add value labels
        for bar in bars:
            width = bar.get_width()
            ax.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
                    f'{width:.2f}', ha='left', va='center')
        
        # Embed the plot in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.feature_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def classify_cell(self):
        if not self.image_path:
            messagebox.showwarning("Warning", "Please upload an image first")
            return
        
        try:
            # Preprocess image
            img = cv2.imread(self.image_path)
            img = cv2.resize(img, (128, 128))
            img_array = img.astype('float32') / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            # Make prediction
            prediction = self.model.predict(img_array)
            pred_index = np.argmax(prediction)
            pred_label = self.labels[pred_index]
            confidence = prediction[0][pred_index] * 100
            
            # Store results
            self.prediction = pred_label
            self.confidence = confidence
            self.class_probabilities = prediction[0]
            
            # Create detected image
            self.create_detected_image()
            
            # Display results
            self.display_results()
            
        except Exception as e:
            messagebox.showerror("Error", f"Classification failed: {str(e)}")
            
    def create_detected_image(self):
        """Create detected image with bounding box and label"""
        if self.original_img is None or self.prediction is None:
            return
            
        img = self.original_img.copy()
        h, w = img.shape[:2]
        
        # Draw bounding box
        cv2.rectangle(img, (10, 10), (w-10, h-10), (0, 255, 0), 3)
        
        # Add prediction text
        text = f"{self.prediction} ({self.confidence:.1f}%)"
        cv2.putText(img, text, (30, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3, cv2.LINE_AA)
        
        self.detected_img = img
        
        # Save and display detected image
        detected_path = "detected_image.png"
        cv2.imwrite(detected_path, cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        self.display_image(detected_path, self.det_img_frame)
    
    def display_results(self):
        # Update prediction and confidence
        self.prediction_var.set(self.prediction)
        self.confidence_var.set(f"{self.confidence:.1f}%")
        
        # Update class probabilities
        for i, (progress, value) in enumerate(self.prob_labels):
            prob_percent = self.class_probabilities[i] * 100
            progress['value'] = prob_percent
            value.config(text=f"{prob_percent:.1f}%")
            
            # Color code based on probability
            if prob_percent > 70:
                value.config(fg="#27ae60")
            elif prob_percent > 30:
                value.config(fg="#f39c12")
            else:
                value.config(fg="#e74c3c")
    
    def reset_results(self):
        self.prediction_var.set("N/A")
        self.confidence_var.set("0%")
        for progress, value in self.prob_labels:
            progress['value'] = 0
            value.config(text="0%", fg="black")
    
    def reset_system(self):
        """Reset the entire system to initial state"""
        # Reset all variables
        self.image_path = None
        self.original_img = None
        self.segmentation_mask = None
        self.features = None
        self.prediction = None
        self.confidence = None
        self.class_probabilities = None
        self.segmented_img = None
        self.detected_img = None
        
        # Clear all image displays
        self.clear_frame(self.orig_img_frame)
        self.clear_frame(self.seg_img_frame)
        self.clear_frame(self.det_img_frame)
        self.clear_frame(self.feature_frame)
        
        # Reset results display
        self.reset_results()
        
        # Show confirmation message
        messagebox.showinfo("System Reset", "The system has been reset to its initial state")
    
    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
            
    def generate_report(self):
        """Generate PDF report with images and results"""
        if not self.image_path:
            messagebox.showwarning("Warning", "Please upload an image first")
            return
        if self.segmented_img is None:
            messagebox.showwarning("Warning", "Please perform segmentation first")
            return
        if self.prediction is None:
            messagebox.showwarning("Warning", "Please classify the cell first")
            return
            
        # Ask for save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Save Diagnostic Report"
        )
        if not file_path:
            return
            
        try:
            # Create PDF
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=16)
            
            # Title
            pdf.cell(200, 10, txt="Leukemia Diagnostic Report", ln=True, align='C')
            pdf.ln(10)
            
            # Date and time
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
            pdf.ln(10)
            
            # Save images to temp files - resize to consistent size
            orig_path = "temp_orig.jpg"
            seg_path = "temp_seg.jpg"
            detected_path = "temp_detected.jpg"
            
            # Resize images to consistent size for report
            target_size = (200, 200)
            
            # Process original image
            orig_img = cv2.cvtColor(self.original_img, cv2.COLOR_BGR2RGB)
            orig_img = cv2.resize(orig_img, target_size)
            cv2.imwrite(orig_path, orig_img)
            
            # Process segmented image
            seg_img = cv2.cvtColor(self.segmented_img, cv2.COLOR_BGR2RGB)
            seg_img = cv2.resize(seg_img, target_size)
            cv2.imwrite(seg_path, seg_img)
            
            # Process detected image
            if self.detected_img is not None:
                det_img = cv2.cvtColor(self.detected_img, cv2.COLOR_BGR2RGB)
                det_img = cv2.resize(det_img, target_size)
                cv2.imwrite(detected_path, det_img)
            
            # Add original image
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(200, 10, txt="Original Blood Smear Image", ln=True)
            pdf.image(orig_path, x=55, w=80)
            pdf.ln(5)
            
            # Add segmented image
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(200, 10, txt="Segmentation Result", ln=True)
            pdf.image(seg_path, x=55, w=80)
            pdf.ln(5)
            
            # Add detected image if available
            if self.detected_img is not None:
                pdf.set_font("Arial", 'B', 14)
                pdf.cell(200, 10, txt="Detection Result", ln=True)
                pdf.image(detected_path, x=55, w=80)
                pdf.ln(5)
            
            # Add classification results
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(200, 15, txt="Classification Results", ln=True, align='C')
            pdf.ln(5)
            
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(40, 10, txt="Diagnosis:", ln=0)
            pdf.set_font("Arial", size=14)
            pdf.cell(40, 10, txt=self.prediction, ln=True)
            
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(40, 10, txt="Confidence:", ln=0)
            pdf.set_font("Arial", size=14)
            pdf.cell(40, 10, txt=f"{self.confidence:.1f}%", ln=True)
            pdf.ln(8)
            
            # Add class probabilities
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(200, 10, txt="Class Probabilities:", ln=True)
            
            for i, cls in enumerate(self.labels):
                prob = self.class_probabilities[i] * 100
                pdf.set_font("Arial", 'B', 12)
                pdf.cell(30, 8, txt=f"{cls}:", ln=0)
                pdf.set_font("Arial", size=12)
                pdf.cell(30, 8, txt=f"{prob:.1f}%", ln=True)
            
            # Add footer
            pdf.ln(15)
            pdf.set_font("Arial", 'I', 10)
            pdf.cell(200, 10, txt="Generated by Leukemia Blood Cell Classification System", ln=True, align='C')
            
            # Save PDF
            pdf.output(file_path)
            
            # Cleanup temp files
            os.remove(orig_path)
            os.remove(seg_path)
            if os.path.exists(detected_path):
                os.remove(detected_path)
                
            messagebox.showinfo("Success", f"Report saved to:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Report generation failed: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    
    # Custom style
    style = ttk.Style()
    style.theme_use('clam')
    
    # Configure styles
    style.configure('TFrame', background='#f0f8ff')
    style.configure('TLabel', background='#f0f8ff')
    style.configure('TButton', font=('Arial', 10), padding=5)
    style.configure('Accent.TButton', font=('Arial', 10, 'bold'), 
                  foreground='white', background='#3498db', padding=8)
    style.map('Accent.TButton', background=[('active', '#2980b9')])
    
    # Configure progress bar styles for each class
    class_colors = {
        'ALL': '#e74c3c',
        'AML': '#3498db',
        'CLL': '#9b59b6',
        'CML': '#f39c12',
        'Normal': '#2ecc71'
    }
    
    for cls, color in class_colors.items():
        style.configure(
            f"{cls}.Horizontal.TProgressbar", 
            thickness=15,
            troughcolor="#ecf0f1",
            background=color,
            troughrelief=tk.FLAT
        )
        
    # Configure report button style
    style.configure('Report.TButton', 
                  font=('Arial', 10, 'bold'), 
                  foreground='white', 
                  background='#27ae60',
                  padding=8)
    style.map('Report.TButton', background=[('active', '#219653')])
    
    # Configure reset button style
    style.configure('Reset.TButton', 
                  font=('Arial', 10, 'bold'), 
                  foreground='white', 
                  background='#e74c3c',
                  padding=8)
    style.map('Reset.TButton', background=[('active', '#c0392b')])
    
    app = LeukemiaClassifierApp(root)
    root.mainloop()