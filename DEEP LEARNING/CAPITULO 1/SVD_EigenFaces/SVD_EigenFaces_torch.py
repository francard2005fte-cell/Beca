import matplotlib.pyplot as plt
import numpy as np
import os
import scipy.io
import torch
import time
plt.rcParams["figure.figsize"] = [8, 8]
plt.rcParams.update({"font.size": 18})

start_time = time.time()
mat_content = scipy.io.loadmat(os.path.join("DATA", "allFaces.mat"))
faces = mat_content["faces"]
m = int(mat_content["m"])
n = int(mat_content["n"])
nfaces = np.ndarray.flatten(mat_content["nfaces"]).astype(int)

device = "cuda"
with(torch.no_grad()):
    # Defino personas para entrenamiento = 36
    TrainingFaces = torch.tensor(faces[:,:np.sum(nfaces[:36])], device=device, dtype=torch.float32)
    avgface = torch.mean(TrainingFaces,axis=1)

    # Centra la data
    if torch.cuda.is_available():
        X = torch.tensor(TrainingFaces - torch.tile(avgface,(TrainingFaces.shape[1],1)).T, device = device)
        U, S, VT = torch.linalg.svd(X, full_matrices=False)
    else:
        print("Cuda is not available")


    # Reconstruccion de imagen
    testFace = torch.tensor(faces[:, np.sum(nfaces[:36])], device = device) # Primera foto del 37

    fig2 = plt.figure()
    ax1 = fig2.add_subplot(121)
    img_avg = ax1.imshow(np.reshape(testFace.cpu(), (m,n)).T)
    img_avg.set_cmap("gray")
    plt.title("Foto Original")
    plt.axis("off")
    plt.show()

    testFaceMS = testFace - avgface
    r_list = [25, 400, 1600]

    for r in r_list:
        reconFace = avgface + U[:,:r] @ U[:,:r].T @ testFaceMS
        img = plt.imshow(np.reshape(reconFace.cpu(),(m,n)).T)
        img.set_cmap("gray")
        plt.title(f"r = {str(r)}")
        plt.axis("off")
        plt.show()

    print(f"Tiempo total del programa: {time.time()-start_time}")