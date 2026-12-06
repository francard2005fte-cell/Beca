import matplotlib.pyplot as plt
import numpy as np
import os
import scipy.io
plt.rcParams["figure.figsize"] = [10, 10]
plt.rcParams.update({"font.size": 18})

mat_content = scipy.io.loadmat(os.path.join("DATA", "allFaces.mat"))
faces = mat_content["faces"]
m = int(mat_content["m"])
n = int(mat_content["n"])
nfaces = np.ndarray.flatten(mat_content["nfaces"]).astype(int)

allPersons = np.zeros((6*n, 6*m))
count = 0

# Genera Imagen de las 36 personas
for j in range(6):
    for k in range(6):
        allPersons[j*n : (j+1)*n, k*m : (k+1)*m] = np.reshape(faces[:,np.sum(nfaces[:count])], (m,n)).T
        count += 1

img = plt.imshow(allPersons)
img.set_cmap("gray")
plt.axis("off")
plt.show()

# Muestra de cada cara con cada foto
for person in range(len(nfaces)):
    subset = faces[:, sum(nfaces[:person]) : sum(nfaces[: (person+1)])]
    allfaces = np.zeros((8*n, 8*m))

    count2 = 0
    for j in range(8):
        for k in range(8):
            if count2 < nfaces[person]:
                allfaces[j*n : (j+1)*n, k*m : (k+1)*m] = np.reshape(subset[:,count2], (m,n)).T
                count2 += 1

    img2 = plt.imshow(allfaces)
    img2.set_cmap("gray")
    plt.axis("off")
    plt.show()