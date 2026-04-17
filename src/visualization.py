import matplotlib.pyplot as plt

def plot_category(data):
    # Convert to positive (for visualization)
    data = data[data < 0] * -1

    data.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.ylabel("")  # remove label
    plt.show()
