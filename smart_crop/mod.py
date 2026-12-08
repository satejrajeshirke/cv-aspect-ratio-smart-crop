def center_crop_box(w, h, target_w, target_h):
    x = max(0, (w - target_w) // 2); y = max(0, (h - target_h) // 2)
    return (x, y, x + target_w, y + target_h)
