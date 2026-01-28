import matplotlib.pyplot as plt
# x = [1, 2, 3, 4, 5]
# y1 = [i**2 for i in x]
# y2 = [i**3 for i in x]

# plt.plot(x, y1, label="y = x^2")
# plt.plot(x, y2, label="y = x^3")

# plt.xlabel("X-axis",color='blue')
# plt.ylabel("Y-axis",color='red')
# plt.title("Multiple Lines with Labels",loc='left')
# plt.legend(loc="upper left")  # specify legend location
# plt.grid(color='blue',linestyle='--',axis='x')
# plt.show()

# import matplotlib.pyplot as plt

# x = [1,2,3,4,5]
# y = [i**2 for i in x]
# plt.figure(edgecolor="blue")

# plt.plot(x,y)
# plt.xticks([1,2,3,4,5], ["One","Two","Three","Four","Five"], rotation=45, fontsize=12, color="blue", fontweight="bold")
# plt.yticks([0,5,10,15,20,25], rotation=90, fontsize=10, color="red")

# plt.show()

# import matplotlib.pyplot as plt

# plt.figure(num="My Plot", figsize=(7,5), dpi=120,
#            facecolor="lightyellow", frameon=True)

# x = [1,2,3,4,5]
# y = [i**2 for i in x]
# plt.plot(x, y, label="y=x^2")

# plt.title("Custom Figure Example")
# plt.legend()
# plt.show()
# import matplotlib.pyplot as plt

# # Data
# categories = ["A", "B", "C", "D", "E"]
# values = [5, 7, 3, 8, 6]

# pie chart 
import matplotlib.pyplot as plt

# Data
sizes = [30, 25, 20, 15, 10]
labels = ["A", "B", "C", "D", "E"]
colors = ["gold", "skyblue", "lightgreen", "salmon", "violet"]
explode = [0.1, 0, 0, 0, 0]  # highlight the first slice

# Pie Chart
plt.pie(
    x=sizes,
    labels=labels,           # category names
    colors=colors,           # slice colors
    explode=explode,         # offset for slices
    autopct="%1.1f%%",       # percentage display
    startangle=90,           # start from 90° (top)
    shadow=True,             # adds shadow
    radius=1.2,              # size of pie
    counterclock=True        # direction of slices
)

plt.title("Pie Chart with Attributes")
plt.show()


