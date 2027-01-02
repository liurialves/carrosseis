import sys, time, torch, numpy as np
from spandrel import ModelLoader
from PIL import Image
torch.set_grad_enabled(False)
m = ModelLoader().load_from_file('/home/claude/sr/RealESRGAN_x4plus.pth').eval()
T, P = 192, 12
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255; h, w, _ = a.shape
out = np.zeros((h * 4, w * 4, 3), np.float32); t0 = time.time()
for y in range(0, h, T):
    for x in range(0, w, T):
        y0, x0 = max(y - P, 0), max(x - P, 0); y1, x1 = min(y + T + P, h), min(x + T + P, w)
        t = torch.from_numpy(a[y0:y1, x0:x1]).permute(2, 0, 1)[None]
        o = m(t)[0].permute(1, 2, 0).clamp(0, 1).numpy()
        yy, xx = (y - y0) * 4, (x - x0) * 4; hh, ww = (min(y + T, h) - y) * 4, (min(x + T, w) - x) * 4
        out[y * 4:y * 4 + hh, x * 4:x * 4 + ww] = o[yy:yy + hh, xx:xx + ww]
Image.fromarray((out * 255).round().astype(np.uint8)).save(dst, quality=95)
print(src[-20:], (h, w), '->', out.shape[:2], round(time.time() - t0, 1), 's')
