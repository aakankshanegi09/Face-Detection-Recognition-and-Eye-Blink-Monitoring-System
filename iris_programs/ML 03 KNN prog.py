from sklearn.datasets import load_iris
# from sklearn import  tree
# from sklearn.metrics import accuracy_score
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import cross_val_score


iris = load_iris()
# print(iris)

# print(iris.feature_names)
# print(iris.target_names)
# # # print(iris.DESCR)
# print(iris.data[0])
# print(iris.target[0])

removed = [0,65,120,5,30,122,144]

# print(iris.data[removed])
new_data = np.delete(iris.data, removed, axis=0)
print(new_data)
new_target = np.delete(iris.target, removed)
print(new_target)

#  Instantiate learning model (k = 3)
classifier = KNeighborsClassifier(n_neighbors=5)

# Train the model 0,65,120,5,30,122,144,88,44
classifier.fit(new_data, new_target)

# print(iris.data[removed])
# print(iris.target[removed])

# Predicting the Test set results  0,65,120,5,30,122,144,88,44
prediction = classifier.predict(iris.data[removed])

print("Origional Labels as per data", iris.target[removed])
print("Labels predicted as per algo : ", prediction)