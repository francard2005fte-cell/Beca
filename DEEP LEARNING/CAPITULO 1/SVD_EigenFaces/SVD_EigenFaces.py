import matplotlib.pyplot as plt
import numpy as np
import os
import scipy.io
import time

start_time = time.time()
plt.rcParams["figure.figsize"] = [8, 8]
plt.rcParams.update({"font.size": 18})

mat_content = scipy.io.loadmat(os.path.join("DATA", "allFaces.mat"))
faces = mat_content["faces"]
m = int(mat_content["m"])
n = int(mat_content["n"])
nfaces = np.ndarray.flatten(mat_content["nfaces"]).astype(int)

# Defino personas para entrenamiento = 36
TrainingFaces = faces[:,:np.sum(nfaces[:36])]
avgface = np.mean(TrainingFaces,axis=1)

# Centra la data
X = TrainingFaces - np.tile(avgface,(TrainingFaces.shape[1],1)).T
U, S, VT = np.linalg.svd(X, full_matrices=0)


# EJEMPLO DE COMO SE VE EL U a comparacion de la imagen real
# fig1 = plt.figure()
# ax1 = fig1.add_subplot(121)
# img_avg = ax1.imshow(np.reshape(avgface,(m,n)).T)
# img_avg.set_cmap("gray")
# plt.axis("off")

# ax2 = fig1.add_subplot(122)
# img_u1 = ax2.imshow(np.reshape(U[:,0], (m,n)).T)
# img_u1.set_cmap("gray")
# plt.axis("off")
# plt.show()

# Reconstruccion de imagen
testFace = faces[:, np.sum(nfaces[:36])] # Primera foto del 37

fig2 = plt.figure()
ax1 = fig2.add_subplot(121)
img_avg = ax1.imshow(np.reshape(testFace, (m,n)).T)
img_avg.set_cmap("gray")
plt.title("Foto Original")
plt.axis("off")
# plt.show()

testFaceMS = testFace - avgface
r_list = [25, 50, 100, 200, 400, 800, 1600]

# for r in r_list:
#     reconFace = avgface + U[:,:r] @ U[:,:r].T @ testFaceMS
#     img = plt.imshow(np.reshape(reconFace,(m,n)).T)
#     img.set_cmap("gray")
#     plt.title(f"r = {str(r)}")
#     plt.axis("off")
#     plt.show()

print(f"Tiempo total del programa: {time.time()-start_time}")