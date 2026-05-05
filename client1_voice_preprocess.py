import os
import numpy as np
import librosa
import joblib

X = []
y = []

for label in ["real","fake"]:
    folder = f"raw_data/voice_small/{label}"

    for file in os.listdir(folder):
        if file.endswith(".wav"):
            path = os.path.join(folder,file)

            audio, sr = librosa.load(path, sr=16000)
            mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
            mfcc_mean = np.mean(mfcc.T, axis=0)

            X.append(mfcc_mean)
            y.append(0 if label=="real" else 1)

joblib.dump((X,y),"features/voice_features.pkl")

print("✅ Voice MFCC extraction done")
