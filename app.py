
from src.model import train_model


if __name__ == "__main__":

    print("Starting Iris ML Application...")

    accuracy = train_model()

    print(f"Model Accuracy: {accuracy:.4f}")

    print("ML Application executed successfully!")
