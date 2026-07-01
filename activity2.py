import numpy
import matplotlib.pyplot as visual

x = numpy.arange(-1,10)
func1= 2*x**2+3
func2= 5*x+1

visual.plot(x, func1, marker=".", linestyle="dotted", color="aqua", label="2x^2+3")
visual.plot(x, func2, marker="P", linestyle="solid", color="green", label="5x+1",)

visual.title("Graphs")
visual.xlabel("X-values")
visual.ylabel("Y-values")
visual.legend()
visual.show()



