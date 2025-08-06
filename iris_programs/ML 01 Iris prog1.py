from sklearn.datasets import load_iris
from sklearn import  tree
from sklearn.metrics import accuracy_score
import numpy as np
from sklearn.model_selection import train_test_split

# Load Dataset
iris = load_iris()
# print(iris)

# Print Features or input attributes
# print(iris.feature_names)

# print()

# Print Output or Label
# print(iris.target_names)

# print description
# print(iris.DESCR)
#
# print(iris.data[105])
# print(iris.target[105])
#
removed = [1,20,71,101,50,55, 130,10,30,45,60]  # Test data
# # # Output [0, 0, 1, 2, 1 ,1, 2,0, 0,0, 1]
# print(iris.data[removed])
# print(iris.target[removed])
# # # # #
new_data = np.delete(iris.data, removed, axis=0)  # Training Data input
new_target = np.delete(iris.target, removed)  #Traing Data Output
# # # # #
# # # print(iris.data)
# # # # # #
# # # # # # # Model
clf = tree.DecisionTreeClassifier()
# # # # #
# # # # # # # Train
clf = clf.fit(new_data, new_target)
# # # #
# # # # # # Prediction
prediction = clf.predict(iris.data[removed])  # Test Data
print("Origional Labels as per data : ", iris.target[removed])
print("Labels predicted as per algo : ", prediction)