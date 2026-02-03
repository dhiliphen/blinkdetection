import urllib.request
import bz2

url = "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2"
print("Downloading shape_predictor_68_face_landmarks.dat.bz2...")
urllib.request.urlretrieve(url, "shape_predictor_68_face_landmarks.dat.bz2")

print("Extracting...")
with bz2.open("shape_predictor_68_face_landmarks.dat.bz2", 'rb') as f:
    with open("shape_predictor_68_face_landmarks.dat", 'wb') as out:
        out.write(f.read())

print("Done!")
