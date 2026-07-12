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

x = sp.symbols('x')
u = sp.Function('u')


'''
Install Qt Designer?
'''


# class definition
class SolverTISE:
    def __init__(self):
        e = const.e
        pi = const.pi
        h_bar = const.hbar # J * s
        q_e = const.elementary_charge # C
        m_e = const.electron_mass # kg
        m_p = const.proton_mass # kg
        eV = const.electron_volt # J

        # set default values
        with open('./solvers/config/defaults.json', 'r') as file:
            json_file = json.load(file)
            defaults = json_file["SolverTISE"]

            # units
            self.unitTime = defaults["Units"]["time"]
            self.unitMass = defaults["Units"]["mass"]
            self.unitEnergy = defaults["Units"]["energy"]
            self.unitCharge = defaults["Units"]["charge"]
            self.unitHBar = defaults["Units"]["hBar"]
            self.permittivity = defaults["Units"]["permittivity"]
            self.permeability = defaults["Units"]["permeability"]
            self.speedOfLight = defaults["Units"]["speedOfLight"]

    def x_U_refresh_(self):
        self.x = np.linspace(self.xMin, self.xMax, self.xN)
        if self.UFunc is not None:
            self.UArray = self.UFunc(self.x)
        else:
            pass

    def U_clear_(self):
        self.UFunc = None
        self.UArray = None

    # TODO: Finish plotting method
    def plot_(self, plotWindow):
        if self.UFunc is not None:
            #if plotWindow.getPlotItem().
            plotWindow.plot(self.x, self.UArray, "Potential Energy")
        else:
            pass

    # TODO: Figure out how to remove a curve from a pyqtgraph plot
    def removeCurve_(self, curve):
        pass

    # TODO: Implement method to parse potential energy string into a function
    def readPotential(self, potentialString, plotWindow = None):
        try:
            expr = sp.sympify(potentialString)
            expr = expr.subs(u(x), sp.Heaviside(x))
            self.UFunc = sp.lambdify(x, expr, 'numpy')
            self.UArray = self.UFunc(self.x)
            #self.plot_(plotWindow)
        except:
            self.U_clear_()
            #self.removeCurve_()

    # TODO: Method to define the Hamiltonian matrix
    def defineHamiltonian(self):
        pass

    # TODO: Method to solve the TISE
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