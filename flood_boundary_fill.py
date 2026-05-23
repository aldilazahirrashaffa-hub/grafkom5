import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.colors import ListedColormap

warna_map = ListedColormap(['#FFFFFF', '#000000', '#A0A0A0', '#FF4B4B', '#1F77B4'])

grid1 = np.zeros((15, 15), dtype=int)
grid2 = np.zeros((15, 15), dtype=int)

grid1[2, 2:13] = 1; grid1[12, 2:13] = 1
grid1[2:13, 2] = 1; grid1[2:13, 12] = 1

grid2[4:11, 4:11] = 2

list_b = [grid1.copy()]
list_f = [grid2.copy()]

def b_fill(grid, x, y, f_color, b_color):
    h, w = grid.shape
    if x < 0 or x >= h or y < 0 or y >= w:
        return
    
    current = grid[x, y]
    if current != b_color and current != f_color:
        grid[x, y] = f_color
        list_b.append(grid.copy())
        
        b_fill(grid, x + 1, y, f_color, b_color)
        b_fill(grid, x - 1, y, f_color, b_color)
        b_fill(grid, x, y + 1, f_color, b_color)
        b_fill(grid, x, y - 1, f_color, b_color)

def f_fill(grid, x, y, baru, lama=None):
    h, w = grid.shape
    if x < 0 or x >= h or y < 0 or y >= w:
        return
    if lama is None:
        lama = grid[x, y]
    if grid[x, y] != lama or grid[x, y] == baru:
        return
        
    grid[x, y] = baru
    list_f.append(grid.copy())
    
    f_fill(grid, x + 1, y, baru, lama)
    f_fill(grid, x - 1, y, baru, lama)
    f_fill(grid, x, y + 1, baru, lama)
    f_fill(grid, x, y - 1, baru, lama)

b_fill(grid1, 7, 7, 3, 1)
f_fill(grid2, 7, 7, 4)

total_frame = max(len(list_b), len(list_f))
while len(list_b) < total_frame:
    list_b.append(list_b[-1])
while len(list_f) < total_frame:
    list_f.append(list_f[-1])

fig, ax = plt.subplots(1, 2, figsize=(12, 6))

img1 = ax[0].imshow(list_b[0], cmap=warna_map, vmin=0, vmax=4)
ax[0].set_title("Proses Perubahan Boundary-Fill")

img2 = ax[1].imshow(list_f[0], cmap=warna_map, vmin=0, vmax=4)
ax[1].set_title("Proses Perubahan Flood-Fill")

def update_plot(frame):
    img1.set_array(list_b[frame])
    img2.set_array(list_f[frame])
    
    ax[0].grid(True, color='#D3D3D3', linewidth=0.5)
    ax[1].grid(True, color='#D3D3D3', linewidth=0.5)
    
    ax[0].set_xticks(range(15)); ax[0].set_yticks(range(15))
    ax[1].set_xticks(range(15)); ax[1].set_yticks(range(15))
    
    return [img1, img2]

animasi = animation.FuncAnimation(fig, update_plot, frames=total_frame, interval=60, blit=False, repeat=False)

plt.show()