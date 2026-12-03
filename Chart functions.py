

def prediction_scatter_graph(label_x,label_y,data_optionx,data_optiony_1var,data_optiony_2var):
    plt.figure(figsize=(8, 5))
    plt.scatter(data_optionx, data_optiony_1var,color="green",label="raw data")
    plt.plot(data_optionx,data_optiony_2var,color="blue",label="predicted data")
    plt.title(f"{label_y} in function of {label_x}")
    plt.xlabel(label_x)
    plt.ylabel(label_y)
    plt.grid(True)
    plt.legend()
    plt.show()

def do_density_graph(x_var,data):
    plt.figure(figsize=(8, 5))
    sns.kdeplot(data, fill=True)

    plt.title(f"Distribution of {x_var}")
    plt.xlabel(x_var)
    plt.ylabel("Probability density")

    plt.grid(True)
    plt.show()

    print("t")

