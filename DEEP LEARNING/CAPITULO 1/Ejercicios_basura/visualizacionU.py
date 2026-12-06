# import numpy as np
# import matplotlib.pyplot as plt

# # --- 1. Dimensions Setup ---
# height, width = 100, 100
# n_space = height * width  # n = 10,000
# m_time = 50               # m = 50

# # Let's assume you already computed U_hat via the snapshot method: U_hat = X @ V @ Sigma_inv
# # U_hat shape is (10000, 50)
# # For this example, we will generate synthetic mode data
# U_hat = np.random.randn(n_space, m_time) 

# # --- 2. Extract a Specific Mode ---
# # Let's extract the 1st mode (Column 0), which contains the most energy/variance
# mode_index = 0
# first_mode_vector = U_hat[:, mode_index]  # Shape: (10000,)

# # --- 3. Reshape Back to 2D Spatial Grid ---
# # This is the magic step. The vector is flat, so we bend it back into the original 2D geometry
# first_mode_grid = first_mode_vector.reshape(height, width)  # Shape: (100, 100)

# # --- 4. Plot using plt.imshow() ---
# plt.figure(figsize=(6, 5))

# # We use a diverging colormap ('RdBu' or 'seismic') because modes have positive and negative fluctuations
# plt.imshow(first_mode_grid, cmap='RdBu', interpolation='nearest')

# plt.colorbar(label='Mode Amplitude')
# plt.title(f'Spatial POD Mode {mode_index + 1}')
# plt.xlabel('X Grid')
# plt.ylabel('Y Grid')

# plt.show()
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Define Geometry and Dimensions ---
height, width = 100, 100
n_space = height * width  # 10,000 spatial points
m_modes = 50              # Let's say U_hat has 50 columns

# Create a flat coordinate grid to generate some synthetic wave patterns
y, x = np.ogrid[-3:3:100j, -3:3:100j]

# --- 2. Generate Synthetic U_hat Matrix ---
U_hat = np.zeros((n_space, m_modes))

# NOTA: Primero multiplicamos en 2D, y encerramos TODO entre paréntesis antes del .flatten()

# Mode 1: Large global structures (low frequency)
U_hat[:, 0] = (np.sin(x) * np.exp(-(x**2 + y**2)/4)).flatten()

# Mode 2: Left-right asymmetry
U_hat[:, 1] = (x * np.exp(-(x**2 + y**2)/2)).flatten()

# Mode 3: Top-bottom asymmetry
U_hat[:, 2] = (y * np.exp(-(x**2 + y**2)/2)).flatten()

# Mode 4: High-frequency checkerboard pattern (microstructures)
U_hat[:, 3] = (np.sin(2*x) * np.cos(2*y) * np.exp(-(x**2 + y**2)/2)).flatten()

# Fill the rest with low-amplitude noise
U_hat[:, 4:] = np.random.randn(n_space, m_modes - 4) * 0.05


# --- 3. Plotting Multiple Modes Side-by-Side ---
modes_to_plot = [0, 1, 2, 3]  # Python indices for Modes 1, 2, 3, and 4
n_plots = len(modes_to_plot)

# Create a figure with 1 row and 4 columns
fig, axes = plt.subplots(1, n_plots, figsize=(16, 4), sharey=True)

# Loop through our chosen modes and plot them
for i, mode_idx in enumerate(modes_to_plot):
    # 1. Extract the column vector
    mode_vector = U_hat[:, mode_idx]
    
    # 2. Reshape it back to the 2D physical grid (100x100)
    mode_grid = mode_vector.reshape(height, width)
    
    # 3. Find symmetric color limits centered around 0 
    # (Ensures that 0 is exactly in the middle of our diverging colormap)
    vmax = np.max(np.abs(mode_grid))
    vmin = -vmax
    
    # 4. Plot on the specific subplot axis
    im = axes[i].imshow(mode_grid, cmap='RdBu', vmin=vmin, vmax=vmax, interpolation='nearest')
    
    # 5. Styling each subplot
    axes[i].set_title(f'POD Mode {mode_idx + 1}', fontsize=12)
    axes[i].set_xlabel('X px')
    if i == 0:
        axes[i].set_ylabel('Y px')

# --- 4. Add a Single Shared Colorbar ---
# Instead of cramming 4 colorbars, we place one master colorbar at the right edge
fig.subplots_adjust(right=0.85, wspace=0.1)
cbar_ax = fig.add_axes([0.87, 0.15, 0.02, 0.7]) # [left, bottom, width, height]
fig.colorbar(im, cax=cbar_ax, label='Relative Amplitude')

plt.suptitle('Spatial POD Modes Comparison ($\hat{U}$ Matrix)', fontsize=14, y=1.02)
plt.show()