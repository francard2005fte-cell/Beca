import numpy as np
import pandas as pd
import torch
import matplotlib.pyplot as plt




# device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
device = "cpu"
print(f"Usando el dispositivo: {device}")


#S2

def S2_Unidirec(Pixeles, Long_Max, N_steps, Grafico_S2):
    Start_event = torch.cuda.Event(enable_timing=True)
    end_event = torch.cuda.Event(enable_timing=True)

    # Microestructura en binario
    data = np.fromfile("Data/Esferas.bin", dtype=np.uint8)
    cubo = data.reshape((Pixeles, Pixeles, Pixeles))

    # Intervalos de longitudes
    Longitudes = torch.linspace(0,Long_Max, N_steps)

    Start_event.record()
    with torch.no_grad():
        if torch.accelerator.is_available():
            Tensor_micro = torch.from_numpy(cubo).to(device)

            S1 = (Tensor_micro == 1).float().mean().item()
            print(S1)

            Theta = (2 * torch.pi * torch.rand(1,device=device)).item()
            u = (2 * torch.rand(1,device=device) - 1).float().item()
            Interiores_x = torch.zeros(N_steps, device=device).float()
            x_dir = (np.sqrt(1 - u*u)* np.cos(Theta)).item()
            y_dir = (np.sqrt(1 - u*u)* np.sin(Theta)).item()
            z_dir = u

            for idx, dist in enumerate(Longitudes):
                shift_x = int(x_dir * dist)
                shift_y = int(y_dir * dist)
                shift_z = int(z_dir * dist)
                T_copy = torch.roll(Tensor_micro, shifts = (shift_x,shift_y,shift_z), dims=(0,1,2))

                Interseccion = Tensor_micro * T_copy
                Prob = Interseccion.sum().item() / Tensor_micro.numel()
                Interiores_x[idx] = Prob   
        else:
            print("Error")       
    end_event.record()
    torch.cuda.synchronize()

    tiempo_ms = Start_event.elapsed_time(end_event)
    print(f"Tiempo de ejecución S2 en GPU: {tiempo_ms / 1000:.4f} segundos")


    # Graficar (pasando a CPU al final)
    if Grafico_S2:
        plt.plot(Longitudes, Interiores_x.cpu().numpy(), label="S2(r) - Dirección aleatoria")
        plt.axhline(y=S1**2, color='r', linestyle='--', label="S1^2 (Asintótico)")
        plt.xlabel("Distancia r")
        plt.ylabel("Probabilidad")
        plt.grid()
        plt.legend()
        # plt.show()
        plt.savefig("S2.pdf")



def Rotacion_Rodriguez_torch(d, theta_amp, device):

    # 1. Vector perpendicular 'a'
    # Si dx < 0.9, usamos eje X, si no, eje Y
    if torch.abs(d[0]) < 0.9:
        a = torch.tensor([1.0, 0.0, 0.0], device=device)
    else:
        a = torch.tensor([0.0, 1.0, 0.0], device=device)

    # d x a , Normaliza
    v_perp = torch.linalg.cross(d, a)
    v_perp = v_perp / torch.linalg.norm(v_perp)

    phi = 2 * torch.pi * torch.rand(1, device=device)

    # Eje de rotación k usando la fórmula de Rodrigues sobre v_perp
    # k = v_perp*cos(phi) + (d x v_perp)*sin(phi) 
    d_x_vperp = torch.linalg.cross(d, v_perp)
    k = v_perp*torch.cos(phi) + d_x_vperp*torch.sin(phi)
    k = (k / torch.linalg.norm(k))

    if not isinstance(theta_amp, torch.Tensor):
        theta_amp = torch.tensor(theta_amp, device=device)

    # 4. Inclinar el vector original 'd' un ángulo 'theta_amp' usando el eje 'k'
    # r = d*cos(theta) + (k x d)*sin(theta)
    k_x_d = torch.linalg.cross(k, d)
    r = d * torch.cos(theta_amp) + k_x_d * torch.sin(theta_amp)

    return r / torch.linalg.norm(r)

def S3_Undirec(Pixeles, Long_Max, N_steps, Theta_amplitud, Grafico_S3):
    Start_event = torch.cuda.Event(enable_timing=True)
    end_event = torch.cuda.Event(enable_timing=True)

    # Microestructura en binario
    data = np.fromfile("Data/Esferas.bin", dtype=np.uint8)
    cubo = data.reshape((Pixeles, Pixeles, Pixeles))

    # Intervalos de longitudes
    Longitudes = np.linspace(0,Long_Max, N_steps)

    Start_event.record()
    with torch.no_grad():
        if torch.accelerator.is_available():
            Tensor_micro = torch.from_numpy(cubo).to(device).bool()
            Mascara_Base = (Tensor_micro == 1)

            S1 = Mascara_Base.float().mean().item()
            print(f"Fraccion S1: {S1}")

            Theta = (2 * torch.pi * torch.rand(1,device=device)).item()
            u = (2 * torch.rand(1,device=device) - 1).float().item()

            Interiores_x = torch.zeros((N_steps, N_steps), device=device).float()

            dx = (np.sqrt(1 - u*u)* np.cos(Theta)).item()
            dy = (np.sqrt(1 - u*u)* np.sin(Theta)).item()
            dz = u
            d = torch.tensor([dx,dy,dz], device=device)
            d = d / torch.linalg.norm(d)

            d2 = Rotacion_Rodriguez_torch(d, Theta_amplitud, device=device)

            # phi = (2 * torch.pi* torch.rand(1,device=device)).float().item()

            # x2_dir = x_dir * np.cos(Theta_amplitud)* np.sin(phi)
            # y2_dir = y_dir * np.sin(Theta_amplitud)* np.sin(phi)
            # z2_dir = z_dir* np.cos(phi)
            T2_List = []
            for dist2 in Longitudes:
                s2 = (d2 * dist2).round().long().tolist()
                T2_List.append(torch.roll(Tensor_micro, shifts = (s2), dims=(0,1,2)))


            for id1, dist in enumerate(Longitudes):
                s1 = (d * dist).round().long().tolist()
                T_copy = torch.roll(Tensor_micro, shifts = (s1), dims=(0,1,2))

                Mascara_1 = (Tensor_micro * T_copy)

                for id2, _ in enumerate(Longitudes):

                    # shift_x2 = int(x2_dir * dist2)
                    # shift_y2 = int(y2_dir * dist2)
                    # shift_z2 = int(z2_dir * dist2)

                    Prob1 = (Mascara_1 * T2_List[id2]).sum().item()/ Mascara_1.numel()
                
                    Interiores_x[id1,id2] = Prob1
    end_event.record()
    torch.cuda.synchronize()

    tiempo_ms = Start_event.elapsed_time(end_event)
    print(f"Tiempo de ejecución S3 en GPU: {tiempo_ms / 1000:.4f} segundos")

    if Grafico_S3:
        from mpl_toolkits.mplot3d import Axes3D

        fig = plt.figure(figsize=(10, 7))
        ax = fig.add_subplot(111, projection='3d')

        # Crear la malla de coordenadas
        X, Y = np.meshgrid(Longitudes, Longitudes)
        Z = Interiores_x.cpu().numpy()

        surf = ax.plot_surface(X, Y, Z, cmap='magma', edgecolor='none')

        ax.set_xlabel('Distancia 1')
        ax.set_ylabel('Distancia 2')
        ax.set_zlabel('Probabilidad')
        fig.colorbar(surf, shrink=0.5, aspect=5)
        plt.title('Superficie de Correlación S3')
        # plt.show()
        plt.savefig("S3.pdf")