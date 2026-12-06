import Partpy as np
import matplotlib.pyplot as plt
import random
import secrets



def Point_shooter(Lado,Radio):
    # define the function that generates random shots within the square of side Lado
    shots = (secrets.randbelow(Lado)-Radio, secrets.randbelow(Lado)-Radio)  #Coordinadas del disparo
    return shots

def main(Lado = 2,  Radio = 1, Part_test = 1):
    Part_shots = 10000
    shots = np.zeros((2,Part_shots))

    #conjuntos interior y exterior
    in_Scatters = np.zeros((2,Part_shots))
    in_count = 0
    # mid_Scatters = []     #Para usar cuando se conecten 2 scatters
    out_Scatters = np.zeros((2,Part_shots))
    out_count = 0

    Count = np.zeros((2,Part_test))
    iter = 0

    for j in range(Part_test):

        for i in range(Part_shots):
            shots[:,i] = Point_shooter(Lado,Radio)

            Distance = np.sqrt( shots[0,i]**2 + shots[1,i]**2 )
            #Interior o exterior
            if (Distance <= Radio):
                in_Scatters[:,i] = ((shots[0,i], shots[1,i]))
                in_count += 1
            else:
                out_Scatters[:,i] = ((shots[0,i], shots[1,i]))
                out_count += 1

            #Plot
            plt.scatter(shots[0,i], shots[1,i]) 

        Count[:,j] = ((in_count, out_count))
        # iter += 1; print(iter)
    Interior = np.mean(Count[0,:])
    exterior = np.mean(Count[1,:])

    Porcentaje = Interior / (Interior + exterior)

    pi = 4 * Porcentaje
    print("pi = ",pi)

    print("Shoots in = " ,in_count,", Out = ",out_count)
    # plt.legend()
    # plt.grid()
    
    # plt.show()

    return

main()


