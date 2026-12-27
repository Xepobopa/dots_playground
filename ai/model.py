"""Add NumPy training and probability prediction here, without GUI rendering."""
import numpy as np

from ai.math import sigmoid, binary_cross_entropy
from game.dots import Dots
from gui.constants import COLOR_ORANGE


def prepare_data(dots: Dots, width: int, height: int):
    # Data (x, y)
    x = np.zeros((dots.len(), 2))
    # Colors
    y = np.zeros((dots.len(), 1))

    for i, dot in enumerate(dots):
        x[i] = [normalize(dot.x, width), normalize(dot.y, height)]
        y[i] = [1 if dot.color == COLOR_ORANGE else 0]

    return x, y

def normalize(pos: int, length: int) -> float:
    return 2 * (pos / length) - 1

class NeuralNetwork:
    def __init__(self):
        self.W1 = np.random.normal(0, 0.1, size=(16, 2))
        self.b1 = np.zeros((1, 16))
        self.W2 = np.random.normal(0, 0.1, size=(1, 16))
        self.b2 = np.zeros((1, 1))
        self.learning_rate = 0.1

        self.z_hidden = np.empty((0, 16))
        self.a_hidden = np.empty((0, 16))
        self.z_output = np.empty((0, 1))
        self.a_output = np.empty((0, 1))

    # Accepts input (N, 2)
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.z_hidden = x @ self.W1.T + self.b1
        self.a_hidden = self.activate(self.z_hidden)
        self.z_output = self.a_hidden @ self.W2.T + self.b2
        self.a_output = sigmoid(self.z_output)
        return self.a_output

    def activate(self, x: np.ndarray) -> np.ndarray:
        # return np.tanh(x)
        return np.maximum(0, x)

    def activate_derivative(self):
        # return 1 - np.pow(self.a_hidden, 2)
        return (self.z_hidden > 0).astype(float)

    def backward(self, x: np.ndarray, y: np.ndarray):
        prob = self.forward(x)
        grad_z_output = prob - y
        grad_W2 = (grad_z_output.T @ self.a_hidden) / y.shape[0]
        grad_b2 = (grad_z_output.sum(axis=0, keepdims=True)) / y.shape[0]
        grad_a_hidden = grad_z_output @ self.W2
        grad_z_hidden = grad_a_hidden * self.activate_derivative()
        grad_W1 = (grad_z_hidden.T @ x) / y.shape[0]
        grad_b1 = (grad_z_hidden.sum(axis=0, keepdims=True)) / y.shape[0]
        return grad_W2, grad_b2, grad_W1, grad_b1

    def train_step(self, x: np.ndarray, y: np.ndarray) -> float:
        grad_W2, grad_b2, grad_W1, grad_b1 = self.backward(x, y)
        L = binary_cross_entropy(self.a_output, y)
        self.W2 -= self.learning_rate * grad_W2
        self.b2 -= self.learning_rate * grad_b2
        self.W1 -= self.learning_rate * grad_W1
        self.b1 -= self.learning_rate * grad_b1
        return L

    def predict_proba(self, x: np.ndarray) -> np.ndarray:
        return self.forward(x)
