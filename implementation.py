import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Define a simple feedforward neural network for regression
class ConcreteNN(nn.Module):
    def __init__(self, input_dim):
        super(ConcreteNN, self).__init__()
        self.fc1 = nn.Linear(input_dim, 64)
        self.relu1 = nn.ReLU()
        self.fc2 = nn.Linear(64, 32)
        self.relu2 = nn.ReLU()
        self.fc3 = nn.Linear(32, 1)  # Output layer for regression

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu1(x)
        x = self.fc2(x)
        x = self.relu2(x)
        x = self.fc3(x)
        return x

# Training function
def train_model(model, criterion, optimizer, train_loader, num_epochs=100):
    for epoch in range(num_epochs):
        model.train()
        running_loss = 0.0
        for inputs, targets in train_loader:
            inputs, targets = inputs.float(), targets.float()
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
        if (epoch + 1) % 10 == 0:
            print(f"Epoch [{epoch+1}/{num_epochs}], Loss: {running_loss/len(train_loader):.4f}")

# Evaluation function
def evaluate_model(model, test_loader):
    model.eval()
    predictions, actuals = [], []
    with torch.no_grad():
        for inputs, targets in test_loader:
            inputs, targets = inputs.float(), targets.float()
            outputs = model(inputs)
            predictions.append(outputs.numpy())
            actuals.append(targets.numpy())
    predictions = np.vstack(predictions)
    actuals = np.vstack(actuals)
    mse = np.mean((predictions - actuals) ** 2)
    print(f"Mean Squared Error on Test Data: {mse:.4f}")

if __name__ == '__main__':
    # Generate dummy data for concrete mixture design
    np.random.seed(42)
    torch.manual_seed(42)
    num_samples = 500
    num_features = 8  # Example: cement, water, sand, etc.
    
    # Simulate features (e.g., material properties) and target (e.g., compressive strength)
    X = np.random.rand(num_samples, num_features) * 100
    y = (0.3 * X[:, 0] + 0.2 * X[:, 1] - 0.1 * X[:, 2] + 
         0.05 * X[:, 3] + 0.4 * X[:, 4] + np.random.randn(num_samples) * 5).reshape(-1, 1)

    # Split data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Standardize the data
    scaler_X = StandardScaler()
    scaler_y = StandardScaler()
    X_train = scaler_X.fit_transform(X_train)
    X_test = scaler_X.transform(X_test)
    y_train = scaler_y.fit_transform(y_train)
    y_test = scaler_y.transform(y_test)

    # Convert data to PyTorch tensors
    train_data = torch.utils.data.TensorDataset(torch.tensor(X_train), torch.tensor(y_train))
    test_data = torch.utils.data.TensorDataset(torch.tensor(X_test), torch.tensor(y_test))

    train_loader = torch.utils.data.DataLoader(train_data, batch_size=32, shuffle=True)
    test_loader = torch.utils.data.DataLoader(test_data, batch_size=32, shuffle=False)

    # Initialize model, loss function, and optimizer
    model = ConcreteNN(input_dim=num_features)
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    # Train the model
    train_model(model, criterion, optimizer, train_loader, num_epochs=100)

    # Evaluate the model
    evaluate_model(model, test_loader)