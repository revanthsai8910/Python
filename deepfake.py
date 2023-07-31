from deepface import DeepFace
obj = DeepFace.analyze(img_path = "E:\\GOVT CERTIFICATES\\passport size photo.jpeg",actions=['age','gender','race','emotion'])
print(obj)

#this is the code
