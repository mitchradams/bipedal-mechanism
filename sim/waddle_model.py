import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Initial parameters
init_r = 1.5
init_L = 7.0
init_xf = 0.0
init_yf = -3.0
theta = np.arange(0, 2 * np.pi, 0.05)

def compute_linkage(r, L, xf, yf):
    x1 = r * np.cos(theta)
    y1 = r * np.sin(theta)
    
    # Avoid division by zero when xf == x1
    dx_f = np.where(np.isclose(xf - x1, 0), 1e-12, xf - x1)
    s = (yf - y1) / dx_f

    dx = np.sign(dx_f) * np.sqrt((L**2) / (1 + s**2))
    x2 = x1 + dx
    y2 = y1 + s * dx
    return x1, y1, x2, y2

# Set up figure and leave room at the bottom for 4 sliders
fig, ax = plt.subplots(figsize=(7, 8))
plt.subplots_adjust(bottom=0.28)

x1, y1, x2, y2 = compute_linkage(init_r, init_L, init_xf, init_yf)

# Plot lines and points (storing references so we can update them in place)
line_rot, = ax.plot(x1, y1, 'o-', markersize=3, label='Rotation')
line_out, = ax.plot(x2, y2, 'o-', markersize=3, label='Output')
pivot_pt, = ax.plot([init_xf], [init_yf], 'rx', markersize=8, markeredgewidth=2, label='Pivot (xf, yf)')

ax.set_xlim(-1.5 * init_L, 1.5 * init_L)
ax.set_ylim(-1.5 * (init_L + init_r), 1.5 * (init_L + init_r))
ax.set_aspect('equal', adjustable='box')
ax.axhline(0, color='black', linewidth=0.5, ls='--')
ax.axvline(0, color='black', linewidth=0.5, ls='--')
ax.grid(color='gray', linestyle='--', linewidth=0.5)
ax.legend(loc='upper right')

# Define slider axes: [left, bottom, width, height]
ax_r  = plt.axes([0.2, 0.18, 0.65, 0.03])
ax_L  = plt.axes([0.2, 0.13, 0.65, 0.03])
ax_xf = plt.axes([0.2, 0.08, 0.65, 0.03])
ax_yf = plt.axes([0.2, 0.03, 0.65, 0.03])

# Create sliders
s_r  = Slider(ax_r,  'r',  0.1, 10.0,  valinit=init_r)
s_L  = Slider(ax_L,  'L',  1.0, 30.0, valinit=init_L)
s_xf = Slider(ax_xf, 'xf', -10.0, 10.0, valinit=init_xf)
s_yf = Slider(ax_yf, 'yf', -10.0, 0.0, valinit=init_yf)

# Update callback
def update(val):
    r, L, xf, yf = s_r.val, s_L.val, s_xf.val, s_yf.val
    x1, y1, x2, y2 = compute_linkage(r, L, xf, yf)
    
    line_rot.set_data(x1, y1)
    line_out.set_data(x2, y2)
    pivot_pt.set_data([xf], [yf])
    
    # Dynamically rescale axes so the curve stays in view
    bound = 1.2 * (L + r)
    ax.set_xlim(-bound, bound)
    ax.set_ylim(-bound, bound)
    fig.canvas.draw_idle()

for s in (s_r, s_L, s_xf, s_yf):
    s.on_changed(update)

plt.show()