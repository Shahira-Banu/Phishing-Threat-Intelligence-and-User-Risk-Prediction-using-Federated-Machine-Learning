import os
import numpy as np
import librosa
import joblib

X=[]
y=[]

for lab in ["real","fake"]:
    folder=f"data/raw/voice/{lab}"

    for f in os.listdir(folder):
        p=os.path.join(folder,f)
        audio,sr=librosa.load(p,sr=16000)
        mfcc=librosa.feature.mfcc(y=audio,sr=sr,n_mfcc=13)
        X.append(mfcc.mean(axis=1))
        y.append(0 if lab=="real" else 1)

joblib.dump((X,y),"features/voice_features.pkl")
print("Voice features done")
