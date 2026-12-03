import csv
def prediction_scatter_graph(label_x,label_y,data_optionx,data_optiony_1var,data_optiony_2var):
    """ plot the predicted data as a blue line and the raw data in green in a graph with the proper label y and x and title """
    plt.figure(figsize=(8, 5))
    plt.scatter(data_optionx, data_optiony_1var,color="green",label="raw data")#this line scatters the raw data
    plt.plot(data_optionx,data_optiony_2var,color="blue",label="predicted data")# this line plots the predicted data
    plt.title(f"{label_y} in function of {label_x}") #this one makes the title using the 2 axis
    plt.xlabel(label_x)
    plt.ylabel(label_y)
    plt.grid(True)
    plt.legend()
    plt.show()

def do_density_graph(label_x,data):
    """ This function helps plot the density graph with proper y and x axis and proper title"""
    plt.figure(figsize=(8, 5))
    sns.kdeplot(data, fill=True) #this line plots the density graph and fills the interior

    plt.title(f"Distribution of {label_x}")
    plt.xlabel(label_x)
    plt.ylabel("Probability density")

    plt.grid(True)
    plt.show()

def output (data,title):
    with open('output.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([title]+data)

def combine_list(list_1,list_2,list_3,list_4):
    list_total=[list_1,list_2,list_3,list_4]
    return list_total
def output(combined_data, title_list):
    with open('output.csv', 'w', newline='') as file:
        writer = csv.writer(file,delimiter=(";"))

        writer.writerow(title)

        for i in range(len(data[0])):
            row = []
            for j in data:
                row.append(j[i])

            writer.writerow(row)



