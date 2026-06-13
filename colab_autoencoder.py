import pandas as pd
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
from sklearn.preprocessing import StandardScaler
from tqdm import tqdm

print("=" * 70)
print("LSTM AUTOENCODER - ANOMALY DETECTION")
print("=" * 70)

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")

df = pd.read_csv('MetroPT3(AirCompressor).csv')
print(f"Loaded {df.shape[0]:,} rows")

sensor_cols = ['TP2', 'TP3', 'Motor_current', 'Oil_temperature', 'H1']
data = df[sensor_cols].values

scaler = StandardScaler()
data_scaled = scaler.fit_transform(data)

seq_length = 60
def create_sequences(data, seq_length=60):
    X = []
    for i in range(len(data) - seq_length):
        X.append(data[i:i+seq_length])
    return np.array(X)

X = create_sequences(data_scaled, seq_length)
print(f"{X.shape[0]:,} sequences")

train_size = int(0.7 * len(X))
X_train = X[:train_size]
X_val = X[train_size:]

X_train_tensor = torch.FloatTensor(X_train).to(device)
X_val_tensor = torch.FloatTensor(X_val).to(device)

class LSTMAutoencoder(nn.Module):
    def __init__(self, input_dim=5, hidden_dim=64):
        super().__init__()
        self.encoder = nn.LSTM(input_dim, hidden_dim, batch_first=True, bidirectional=True)
        self.decoder = nn.LSTM(hidden_dim * 2, input_dim, batch_first=True)
    def forward(self, x):
        enc_out, _ = self.encoder(x)
        dec_out, _ = self.decoder(enc_out)
        return dec_out

model = LSTMAutoencoder().to(device)
print(f"Parameters: {sum(p.numel() for p in model.parameters()):,}")

criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)
batch_size = 512
train_loader = DataLoader(TensorDataset(X_train_tensor, X_train_tensor), batch_size=batch_size, shuffle=True)

epochs = 10
for epoch in range(epochs):
    total_loss = 0
    for batch_x, batch_y in train_loader:
        optimizer.zero_grad()
        loss = criterion(model(batch_x), batch_y)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    print(f"Epoch {epoch+1}: Loss = {total_loss/len(train_loader):.6f}")

val_errors = []
val_loader = DataLoader(TensorDataset(X_val_tensor, X_val_tensor), batch_size=batch_size)
with torch.no_grad():
    for batch_x, batch_y in val_loader:
        output = model(batch_x)
        mse = torch.mean((output - batch_x) ** 2, dim=(1, 2)).cpu().numpy()
        val_errors.extend(mse)

val_errors = np.array(val_errors)
threshold = np.percentile(val_errors, 99)

def count_faults(errors, thr, k):
    anomalies = errors > thr
    count = 0
    fault_count = 0
    for i in range(len(anomalies)):
        count = count + 1 if anomalies[i] else 0
        if count >= k:
            fault_count += 1
    return fault_count

print(f"\nThreshold: {threshold:.6f}")
for k in [1, 3, 5]:
    n = count_faults(val_errors, threshold, k)
    print(f"K={k}: {n:,} anomalies ({n/len(val_errors)*100:.4f}%)")
print("\n✅ Complete!")
