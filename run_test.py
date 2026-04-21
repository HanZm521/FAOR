import torch
import models

model_spec = {
    'name': 'ours',
    'args': {
        'embed_dim': 156,
        'depths': [6, 6, 6, 6, 6, 6],
        'num_heads': [6, 6, 6, 6, 6, 6],
        'atfm': [6, 6, 6, 6, 6, 6],
        'atfm_type': '3conv',
        'use_add_atfm': [1, 1, 1, 1, 1, 1],
        'add_atfm_type': '2conv',
        'c_dim': 156
    }
}
model = models.make(model_spec).cuda()

img_lr = torch.randn(1, 3, 128, 128).cuda()
sample_coords = torch.randn(1, 128*128, 2).cuda()
condition = torch.randn(1, 1, 128, 128).cuda()
lonlat_hr = torch.randn(1, 128*128, 2).cuda()
lonlat_lr = torch.randn(1, 2, 128, 128).cuda()

try:
    pred = model(img_lr=img_lr, sample_coords=sample_coords, condition=condition, lonlat_hr=lonlat_hr, lonlat_lr=lonlat_lr)
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
