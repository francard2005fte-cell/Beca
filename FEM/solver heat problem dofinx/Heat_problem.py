from mallador_rectangulo_four_node_GMSH import malla
from pathlib import Path

from mpi4py import MPI
from dolfinx import default_scalar_type
from dolfinx.io import gmsh as gmshio

from dolfinx.fem import (
    Expression,
    Function,
    functionspace,
    assemble_scalar,
    dirichletbc,
    form,
    locate_dofs_topological,
)

from dolfinx import mesh, io, plot
from dolfinx.fem.petsc import LinearProblem

from ufl import (
    SpatialCoordinate,
    TestFunction,
    TrialFunction,
    div,
    dot,
    dx,
    grad,
    inner,
)

import numpy as np
import matplotlib.pyplot as plt
import ufl
from matplotlib.collections import PolyCollection

def u_ex(mod):
    return lambda x: mod.sin(mod.pi*x[0]) * mod.cos(mod.pi*x[1])

u_ufl = u_ex(ufl)


def DirichletBC(msh, V, facet_tags, metadata):
    tdim = msh.topology.dim
    fdim = tdim - 1

    facets_derecha = facet_tags.find(2)
    facets_abajo = facet_tags.find(1)

    facets_Dc = np.concatenate(
    [facets_abajo, facets_derecha]
    )

    # Grados de libertad
    dofs = locate_dofs_topological(V=V, entity_dim=fdim, entities=facets_Dc)

    u_D = Function(V)
    u_D.interpolate(lambda x: np.sin(np.pi*x[0]) * np.cos(np.pi*x[1]))
    bc = dirichletbc(value=u_D, dofs=dofs)

    # Condiciones de contorno de Neumann
    facets_arriba = facet_tags.find(3)
    facets_izq = facet_tags.find(4)

    values_arriba = np.full(
        len(facets_arriba),
        1,
        dtype=np.int32
    )

    values_izq = np.full(
        len(facets_izq),
        2,
        dtype=np.int32
    )

    facets_Nu = np.concatenate(
        [facets_arriba, facets_izq]
    )

    values = np.concatenate(
        [values_arriba, values_izq]
    )

    facet_tags = mesh.meshtags(
        msh,
        fdim,
        facets_Nu,
        values
    )

    ds = ufl.Measure(
        "ds",
        domain = msh,
        subdomain_data = facet_tags,
        metadata=metadata
    )
    return ds, bc


def Poisson(degree):
    # Crea malla rectangular
    gmsh_model_rank = 0
    mesh_comm = MPI.COMM_WORLD
    mesh_data = gmshio.read_from_msh("rectangulo.msh", mesh_comm, gmsh_model_rank, gdim=2)
    # mesh_data = dolfinx.mesh.Mesh(mesh_comm, mesh_data, gmsh_model_rank, gdim=2)
    msh = mesh_data.mesh
    facet_tags = mesh_data.facet_tags

    # V = functionspace(msh, ("S", degree))
    V = functionspace(msh, ("Lagrange", degree))
    
    # Datos del problema
    u = TrialFunction(V) # Funcion de prueba
    v = TestFunction(V) # Funcion de testeo
    x = SpatialCoordinate(msh)
    # f = 10 * ufl.exp(-((x[0] - 0.5) ** 2 + (x[1] - 0.5) ** 2) / 0.02)
    # e_ex = ufl.sin(ufl.pi*x[0]) * ufl.cos(ufl.pi*x[1])
    q_sup = ufl.sin(ufl.pi*x[0]) * (-ufl.pi*ufl.sin(ufl.pi*x[1]))
    q_izq = -ufl.cos(ufl.pi*x[1]) * (ufl.pi*ufl.cos(ufl.pi*x[0]))
    Q = -(ufl.cos(ufl.pi*x[1]) * (-ufl.pi**2*ufl.sin(ufl.pi*x[0])) + ufl.sin(ufl.pi*x[0]) * (-ufl.pi**2*ufl.cos(ufl.pi*x[1])))

    metadata = {"quadrature_degree": 2}
    ds, bc = DirichletBC(msh, V, facet_tags, metadata)

    dx = ufl.Measure("dx", domain=msh, metadata=metadata)
    a = ufl.inner(ufl.grad(u), ufl.grad(v)) * dx
    L = ufl.inner(Q, v) * ufl.dx + ufl.inner(q_sup, v) * ds(1) + ufl.inner(q_izq, v) * ds(2)

    # Solver
    problem = LinearProblem(
        a,
        L,
        bcs=[bc],
        # petsc_options_prefix="demo_poisson_",
        petsc_options={"ksp_type": "preonly", "pc_type": "lu"},
        petsc_options_prefix="poisson_convergence_",
    )
    uh = problem.solve()
    # assert isinstance(uh, Function)

    # # Visualizacion
    # plt.figure(figsize=(8, 6))
    # ax = plt.gca()

    # # Extraer solo X e Y de las coordenadas
    # coords_2d = msh[:, :2]

    # # Crear una lista con los vértices de cada elemento Q4
    # poligonos = [coords_2d[elemento] for elemento in facet_tags]

    # # Crear la colección de polígonos
    # # Nota: array=T colorea por nodo si usas interpolación, pero PolyCollection 
    # # por defecto mapea un valor por elemento. Para colores nodales exactos, 
    # # se suele promediar la temperatura en el centro del elemento.
    # T_elementos = np.mean(uh[facet_tags], axis=1)

    # coleccion = PolyCollection(
    #     poligonos, 
    #     array=T_elementos, 
    #     cmap='jet', 
    #     edgecolors='black', 
    #     linewidths=0.5
    # )

    # ax.add_collection(coleccion)
    # ax.autoscale_view()

    # cbar = plt.colorbar(coleccion)
    # cbar.set_label('Temperatura', fontsize=12)

    # plt.title('Distribución de Temperaturas (Malla Q4)', fontsize=14)
    # plt.xlabel('Eje X')
    # plt.ylabel('Eje Y')
    # plt.axis('equal')
    # plt.tight_layout()

    # plt.savefig("Grafico_Q4_Poly.png", dpi=300, bbox_inches="tight")
    # plt.close()

    # out_folder = Path("out_poisson")
    # out_folder.mkdir(parents=True, exist_ok=True)
    # with io.XDMFFile(msh.comm, out_folder / "poisson.xmdf", "w") as file:
    #     file.write_mesh(msh)
    #     file.write_function(uh)

    # try:
    #     import pyvista

    #     cells, types, x = plot.vtk_mesh(V)
    #     grid = pyvista.UnstructuredGrid(cells, types, x)
    #     grid.point_data["u"] = uh.x.array.real
    #     grid.set_active_scalars("u")
    #     plotter = pyvista.Plotter()
    #     plotter.add_mesh(grid, show_edges=True)
    #     warped = grid.warp_by_scalar()
    #     plotter.add_mesh(warped)
    #     if pyvista.OFF_SCREEN:
    #         plotter.screenshot(out_folder / "uh_poisson.png")
    #     else:
    #         plotter.show()
    # except ModuleNotFoundError:
    #     print("'pyvista' is required to visualise the solution.")
    #     print("To install pyvista with pip: 'python3 -m pip install pyvista'.")
    return uh, u_ufl(x)

Ns = [1, 2, 4, 6, 8, 11, 14, 18, 32, 40]
h_list, l2_list, h1_list = [], [], []
base = 1.0
altura = 1.0
for N in Ns:
    # Genero malla
    malla(base, altura, 1/N, orden = 1)

    # Error L2
    uh, uex = Poisson(degree=1)
    comm = uh.function_space.mesh.comm
    error_l2 = form((uh - uex)**2 * dx)
    E_l2 = np.sqrt(comm.allreduce(assemble_scalar(error_l2), MPI.SUM))
    if comm.rank == 0:
        print(f"L2-error: {E_l2:.2e}")

    # Error H1
    eh = uh - uex
    error_H1 = form(dot(grad(eh), grad(eh)) * dx)
    E_H1 = np.sqrt(comm.allreduce(assemble_scalar(error_l2), MPI.SUM) + comm.allreduce(assemble_scalar(error_H1), MPI.SUM))
    if comm.rank == 0:
        print(f"H1-error: {E_H1:.2e}")

    h1_list.append(E_H1)
    l2_list.append(E_l2)
    h_list.append(1/np.sqrt(base * altura / N))

for i in range(1, len(h_list)):
    p_l2 = np.log(l2_list[i-1]/l2_list[i]) / np.log(h_list[i-1]/h_list[i])
    p_h1 = np.log(h1_list[i-1]/h1_list[i]) / np.log(h_list[i-1]/h_list[i])
    print(f"N={Ns[i]}: orden L2 = {p_l2:.2f}, orden H1 = {p_h1:.2f}")

plt.loglog(h_list, l2_list, "o-", label="L2 ")
plt.loglog(h_list, h1_list, "s-", label="H1")

# ref_l2_q8 = np.array(l2_list)[-1] * (np.array(h_list) / h_list[-1])**(-3.0)
# ref_l2_q8 = np.array(l2_list)[-1] * (np.array(h_list) / h_list[-1])**(-2.0)
# plt.loglog(h_list, ref_l2_q8, ':', color='#333333', linewidth=1.2, label=r'Teórico $O(h^3)$')


plt.xlabel("h"); plt.ylabel("error"); plt.legend(); plt.show()

plt.savefig("convergencia_poisson.png")