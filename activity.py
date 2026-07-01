import numpy
import matplotlib.pyplot as visual

array1 =  numpy.array([1,2,3,4,5,6,7,8,9])
array2 =  numpy.array([10,20,30,40,50,60,70,80,90])
array3 =  numpy.array([10,12,14,16,18,20,22,24,26])

visual.plot(array1, array2, marker="o", linestyle="dotted", color="teal", label="First line")
visual.plot(array1, array3, marker="D", linestyle="dashed", color="teal", label="Second line", markersize=10, markerfacecolor="orange", markeredgewidth=2, markeredgecolor="black")

visual.fill_between(array1, array2, array3, color="lightblue", alpha=0.3)
visual.title("Velocity-Time graph")
visual.xlabel("Time")
visual.ylabel("Velocity")
visual.xlim(0,10)
visual.ylim(0,100)
visual.legend()
visual.show()