from torch.utils.data import DataLoader
from tqdm import tqdm

loader = DataLoader([1, 2, 3], batch_size=1)
pbar = tqdm(loader)
for i in pbar:
    print("first", i)
for i in pbar:
    print("second", i)
