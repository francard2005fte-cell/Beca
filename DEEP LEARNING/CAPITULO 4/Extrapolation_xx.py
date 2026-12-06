import torch
import matplotlib.pyplot as plt
import numpy as np
with torch.no_grad():
    device="cuda"
    dtype=torch.float32
    plt.rcParams["figure.figsize"] = [18, 12]


    ## Genero intervalo de training y Test
    L = 8; n = 200
    X = torch.linspace(0,L,n, device=device, dtype=dtype)
    X_I = X[:100]; n_I = len(X_I)
    X_E = X[100:]; n_E = len(X_E)

    f_train = X_I**2
    f_test = X_E**2

    ## Grafico fincion original
    fig = plt.figure()
    ax1 = fig.add_subplot(311)
    ax1.plot(X_I.cpu().numpy(), f_train.cpu().numpy(), "r", label="Interpolation")
    ax1.plot(X_E.cpu().numpy(), f_test.cpu().numpy(), "b", label="Extrapolation")
    ax1.grid()
    ax1.legend()
    ax1.set_xlabel(r"$x$")
    ax1.set_ylabel(r"$f(x) = x²$")

    ## Numero maximo de potencias
    M = 20
    ## Conjuntos de error
    Eni = torch.zeros(100,M, device=device, dtype=dtype); Ene = torch.zeros_like(Eni)

    for jj in range(M):

        ## Conjuntos de potencias de x
        phi_i = torch.zeros(n_I, jj, device=device, dtype=dtype)
        phi_e = torch.zeros_like(phi_i)
        for i in range(jj):
            phi_i[:, i] = X_I**i
            phi_e[:, i] = X_E**i

        ## Funcion Real
        f = X**2

        ## Interpolacion y extrapolacion mediante pseudo-inversa
        for i in range(100):
            ## Funciones con fuido
            fni = (X_I**2 + 0.1* torch.rand(len(X_I), device=device, dtype=dtype))
            fnie = (X_E**2 + 0.1* torch.rand(len(X_E), device=device, dtype=dtype))

            ## Coeficientes por MSE y error de cada
            ani = torch.linalg.pinv(phi_i)@fni; fnai = phi_i@ani
            Eni[i, jj] = torch.norm(f_train-fnai)/torch.norm(f_train)

            fnae = phi_e@ani
            Ene[i, jj] = torch.norm(f_test-fnae)/torch.norm(f_test)


    ## Grafico interpolacion
    ax2 = fig.add_subplot(312)
    ax2.plot(np.arange(M), torch.mean(Eni,dim=0).cpu().numpy(), "bo")
    ax2.grid()
    ax2.set_title("Interpolation")
    ax2.set_xlabel(r"$x^p$")
    ax2.set_ylabel(r"Error = $(f(inter)-f(x))/f(inter)$")

    ## Grafico Extrapolacion
    ax3 = fig.add_subplot(313)
    ax3.plot(np.arange(M), torch.mean(Ene,dim=0).cpu().numpy(), "bo")
    ax3.grid()
    ax3.set_title("Extrapolation")
    ax3.set_xlabel(r"$x^p$")
    ax3.set_ylabel(r"Error = $(f(extra)-f(x))/f(extra)$")

    plt.savefig("Error.pdf")