"""Short Logistic Regression demo on Iris dataset.

This script loads Iris, trains a logistic regression model,
and prints accuracy and a small prediction table.
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


def main():
	iris = load_iris()
	X_train, X_test, y_train, y_test = train_test_split(
		iris.data, iris.target, test_size=0.2, random_state=42
	)

	model = LogisticRegression(max_iter=200)
	model.fit(X_train, y_train)

	pred = model.predict(X_test)
	acc = accuracy_score(y_test, pred)

	print(f"Accuracy: {acc*100:.2f}%")
	print("\nSample predictions (predicted -> actual):")
	for p, a in zip(pred, y_test):
		print(f"  {p} -> {a}")

	print("\nClassification report:\n", classification_report(y_test, pred))


if __name__ == "__main__":
	main()

