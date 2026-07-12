# file imports
import json
import numpy as np
import scipy.constants as const
from scipy.sparse import diags
from scipy.linalg import solve_banded
from scipy.sparse.linalg import spsolve
import scipy.linalg as la
from scipy.linalg import eigh_tridiagonal
import sympy as sp
from solvers.SolverTISE import SolverTISE

x = sp.symbols('x')
u = sp.Function('u')


# class definition
class SolverTISE1D(SolverTISE):
    def __init__(self):
        # set default values
        with open('./solvers/config/defaults.json', 'r') as file:
            json_file = json.load(file)
            defaults1D = json_file["SolverTISE"]["1D"]

            # position
            self.xMinWindow = defaults1D["Window"]["xMin"] # unnecessary?
            self.xMaxWindow = defaults1D["Window"]["xMax"] # unnecessary?
            self.xMinSolver = defaults1D["Solver"]["xMin"]
            self.xMaxSolver = defaults1D["Solver"]["xMax"]
            self.xSteps = defaults1D["Solver"]["xSteps"]
            self.x = np.linspace(self.xMin, self.xMax, self.xSteps)

            # potential energy function
            self.UArray = None
            self.UFunc = None
            self.xSym = sp.symbols("x")

            # boundary conditions

    # upon editing  
    def x_U_refresh_(self):
        self.x = np.linspace(self.xMinSolver, self.xMaxSolver, self.xSteps)
        if self.UFunc is not None:
            self.UArray = self.UFunc(self.x)
        else:
            pass

    def U_clear_(self):
        self.UFunc = None
        self.UArray = None

    def plot_(self, plotWindow):
        if self.UFunc is not None:
            #if plotWindow.getPlotItem().
            plotWindow.plot(self.x, self.UArray, "Potential Energy")
        else:
            pass

    def removeCurve_(self, curve):
        pass

    def readPotential(self, potentialString, plotWindow = None):
        try:
            expr = sp.sympify(potentialString)
            self.UFunc = sp.lambdify(x, expr, 'numpy')
            self.UArray = self.UFunc(self.x)
            #self.plot_(plotWindow)
        except:
            self.U_clear_()
            #self.removeCurve_()

    def setXMin(self, min):
        self.xMinSolver = min
        self.x_U_refresh_()

    def setXMax(self, max):
        self.xMaxSolver = max
        self.x_U_refresh_()

    def setXSteps(self, N):
        self.xSteps = N
        self.x_U_refresh_()

    def defineHamiltonian(self):
        pass

    def solveTISE(self):
        pass






'''

DEFINE POTENTIAL, PARAMETERS

# potential
def V(x):
    return x ** 2

# parameters
xmin = -5
xmax = 5
N = 501

dx = (xmax - xmin) / (N - 1)
x = np.linspace(xmin, xmax, N)


DEFINE HAMILTONIAN MATRIX

hbar = 1
m = 0.5

A = -(hbar ** 2) / (2 * m)
diag = V(x) - ((2 * A / (dx ** 2)) * np.ones_like(x))
off_diag = (A / (dx ** 2)) * np.ones(len(x) - 1)



SOLVE EIGENVALUE PROBLEM

minI = 1
maxI = 5
eval, evec = eigh_tridiagonal(diag, off_diag, select = 'i', select_range = (minI - 1, maxI))

legendList = []
for i in range(0, maxI - minI + 1):
    plt.plot(evec[:, i])
    legendList.append(f'n = {minI + i}')
plt.legend(legendList)
plt.grid()
plt.show()
'''