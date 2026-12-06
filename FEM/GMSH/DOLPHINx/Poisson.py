from pathlib import Path

from mpi4py import MPI
from petsc4py.PETSc import ScalarType

import numpy as np

import ufl
from dolfinx import fem, io, mesh, plot
from dolfinx.fem.petsc import LinearProblem
from dolfinx.mesh import meshtags

# Crea malla rectangular
msh = mesh.create_rectangle(
    comm=MPI.COMM_WORLD,
    points=((0.0, 0.0), (1.0, 1.0)),
    n=(32,16),
    cell_type=mesh.CellType.triangle
)
V = fem.functionspace(msh, ("Lagrange", 1))

# Condiciones de contorno de dirichlet
# Extraccion nodos del contorno
tdim = msh.topology.dim
fdim = tdim - 1
facets = mesh.locate_entities_boundary(
    msh,
    dim=fdim,
    marker=lambda x: np.isclose(x[1], 0.0) | np.isclose(x[0], 1.0)
)
# Retorna true si esta en el contorno

# Grados de libertad
dofs = fem.locate_dofs_topological(V=V, entity_dim=fdim, entities=facets)

u_D = fem.Function(V)
u_D.interpolate(lambda x: np.sin(np.pi*x[0]) * np.cos(np.pi*x[1]))
bc = fem.dirichletbc(value=u_D, dofs=dofs)

# Condiciones de contorno de Neumann
facets_arriba = mesh.locate_entities_boundary(
    msh,
    fdim,
    lambda x: np.isclose(x[1], 1.0)
)

facets_izq = mesh.locate_entities_boundary(
    msh,
    fdim,
    lambda x: np.isclose(x[0], 0.0)
)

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

facets = np.concatenate(
    [facets_arriba, facets_izq]
)

values = np.concatenate(
    [values_arriba, values_izq]
)

facet_tags = mesh.meshtags(
    msh,
    fdim,
    facets,
    values
)

ds = ufl.Measure(
    "ds",
    domain = msh,
    subdomain_data = facet_tags
)

# Datos del problema
u = ufl.TrialFunction(V) # Funcion de prueba
v = ufl.TestFunction(V) # Funcion de testeo
x = ufl.SpatialCoordinate(msh)
# f = 10 * ufl.exp(-((x[0] - 0.5) ** 2 + (x[1] - 0.5) ** 2) / 0.02)
e_ex = ufl.sin(ufl.pi*x[0]) * ufl.cos(ufl.pi*x[1])
q_sup = ufl.sin(ufl.pi*x[0]) * (-ufl.pi*ufl.sin(ufl.pi*x[1]))
q_izq = -ufl.cos(ufl.pi*x[1]) * (ufl.pi*ufl.cos(ufl.pi*x[0]))
Q = -(ufl.cos(ufl.pi*x[1]) * (-ufl.pi**2*ufl.sin(ufl.pi*x[0])) + ufl.sin(ufl.pi*x[0]) * (-ufl.pi**2*ufl.cos(ufl.pi*x[1])))
a = ufl.inner(ufl.grad(u), ufl.grad(v)) * ufl.dx
L = ufl.inner(e_ex, v) * ufl.dx + ufl.inner(Q, v) * ufl.dx + ufl.inner(q_sup, v) * ds(1) + ufl.inner(q_izq, v) * ds(2)


# Solver
problem = LinearProblem(
    a,
    L,
    bcs=[bc],
    petsc_options_prefix="demo_poisson_",
    petsc_options={"ksp_type": "preonly", "pc_type": "lu", "ksp_error_if_not_converged": True},
)
uh = problem.solve()
assert isinstance(uh, fem.Function)

e = np.abs(uh - e_ex)

Error_cuadrado = ufl.inner(e,e) * dx


# Visualizacion
out_folder = Path("out_poisson")
out_folder.mkdir(parents=True, exist_ok=True)
with io.XDMFFile(msh.comm, out_folder / "poisson.xmdf", "w") as file:
    file.write_mesh(msh)
    file.write_function(uh)

try:
    import pyvista

    cells, types, x = plot.vtk_mesh(V)
    grid = pyvista.UnstructuredGrid(cells, types, x)
    grid.point_data["u"] = uh.x.array.real
    grid.set_active_scalars("u")
    plotter = pyvista.Plotter()
    plotter.add_mesh(grid, show_edges=True)
    warped = grid.warp_by_scalar()
    plotter.add_mesh(warped)
    if pyvista.OFF_SCREEN:
        plotter.screenshot(out_folder / "uh_poisson.png")
    else:
        plotter.show()
except ModuleNotFoundError:
    print("'pyvista' is required to visualise the solution.")
    print("To install pyvista with pip: 'python3 -m pip install pyvista'.")