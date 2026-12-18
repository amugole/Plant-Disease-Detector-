# 🌿 Plant Disease Detector

A Streamlit application that classifies uploaded potato and tomato leaf images using a TensorFlow/Keras image-classification model.

## ✨ Features

- Upload a leaf image for classification.
- Resize input images to the model's expected 128 × 128 dimensions.
- Display one of the ten configured potato/tomato leaf classes.
- Browse the project's informational and disease-prevention pages.

## 🛠️ Tech Stack

- Python
- Streamlit
- TensorFlow / Keras
- NumPy

## 📂 Repository Contents

- `main.py` — Streamlit application and model inference.
- `Train_plant.ipynb` — training notebook.
- `Test_model.ipynb` — model testing notebook.
- `Untitled.ipynb` — notebook retained from the original project; its purpose should be clarified or it should be removed.
- `home_bg.jpg` — home-page image.
- `test_4.jpeg` — sample image file.

## 🧠 Model File Required

The application expects a trained Keras model named `trainn_model.keras` in the same directory as `main.py`.

**The model file is not currently present in this repository.** Add the trained model file if its size and licensing permit, or provide a reliable download location and update the setup instructions. The application will show a clear error if the file is missing.

You can override the model location with the `PLANT_MODEL_PATH` environment variable.

## 🚀 Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/amugole/Plant-Disease-Detector-.git
   cd Plant-Disease-Detector-
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Place `trainn_model.keras` beside `main.py`, or set `PLANT_MODEL_PATH` to its location.

5. Start the application:

   ```bash
   streamlit run main.py
   ```

## ⚠️ Important Notes

- The class labels and model output order must match the training notebook.
- The repository does not currently document measured accuracy, precision, recall, or a confusion matrix. No performance figures are claimed here.
- Predictions are model outputs for educational demonstration and should not be treated as a substitute for expert agricultural diagnosis.

## 👩‍💻 Author

**Amruta Gole** · [GitHub](https://github.com/amugole)
