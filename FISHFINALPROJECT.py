import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import matplotlib.pyplot as plt
import math 
import seaborn as sns
import csv

def read_func(file): 
    """
    Read Fork Length and Weight from CSV 
    Skip header row, read fork length from column 6 and weight from column 8 in each row.     
    """
    x_list = [] #Fork Length
    y_list=[] #Weight

    try:
        with open(file, "r", newline="") as file:
            content = csv.reader(file)
        
            next(content) #Skips header
            for row in content:
                try:
                    x=float(row[5]) #Fork length
                    y=float(row[7]) #weight 
                except (ValueError): #Skips non-integers
                    continue
                if x <= 0 or y <= 0: #Skips negative integers
                    continue
                x_list.append(x) 
                y_list.append(y)

    except FileNotFoundError: 
        print("The file does not exist")
        return [], []
    return x_list,y_list 

def log_data(x): 

    """ 
    Take Natural Logarithm of every value.
    Used to make Fork Length and Weight relationship linear
    """

    log_list=[] 
    for i in x: 
        value=math.log(i)
        log_list.append(value)
        
    return log_list

def prepare(variable): 
    
    """ Convert a 1D variable list into a 2D numpy array """
    
    Z = np.array(variable)
    Z = Z.reshape(-1,1)
    
    return Z

def train_linear_model(X, Y): # Use log(length) as X and log(weight) as Y

    """ Use two numpy arrays to train a linear regression, which allows to calculate the slope, as well as a predictions model that can be plotted """
    
    model = LinearRegression()
    model.fit(X, Y) # This makes the model learn on X and Y

    linear_predictions = model.predict(X) 
    # Making a predictions model that can be used to plot the linear regression

    return (model,linear_predictions)

def train_polynomial_model(X, Y): # Use length as X and weight as Y

    """ Use two numpy arrays to train a polynomial regression, which allows to create a predictions model that can be plotted """ 

    poly = PolynomialFeatures(degree = 2, include_bias = False)

    X_poly = poly.fit_transform(X) # Transform linear X data into polynomial X data 
    
    model = LinearRegression()
    model.fit(X_poly, Y) # Fitting poly data in a lin. regression -> model learns a poly regression 

    X_smooth = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
    X_smooth_poly = poly.transform(X_smooth)
    Y_smooth = model.predict(X_smooth_poly) # Creating smooth predictions model that can be plotted 

    poly_predictions = (X_smooth, Y_smooth)

    return poly_predictions
  
def prediction_scatter_graph(label_x,label_y, scatter_x, scatter_y, plot_x, plot_y):
    
    """ Using Labels, x,y values as well as prediction models, the function creates a graph """
    
    plt.figure(figsize=(8, 5))
    
    plt.scatter(scatter_x, scatter_y,color="green", alpha=0.5, label="raw data")
    plt.plot(plot_x, plot_y,color="blue",label='predicted data')
    
    plt.title(f"{label_y} in function of {label_x}")
   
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

def combine_list(a,b,c,d):
        """This function takes multiple lists and combines them all to make a 2-dimensional list."""
    list_total=[a,b,c,d]
    return list_total
  
def output(data, title):
    """ This function outputs the data in a csv file  each of the data will be deposited into a different column"""
    with open('output.csv', 'w', newline='') as file:
        writer = csv.writer(file,delimiter=(","))

        writer.writerow(title)

        for i in range(len(data[0])):# Iterates through each position in the lists.
            row = []
            for j in data:  # Extracts the element at the current position from each list
                row.append(j[i]) # Adds that element to the current row

            writer.writerow(row) # Writes the completed row into the CSV file.

def main(): 

    ### READING BLOCK ###
    
    length, weight = read_func("RGCT and Drought.Fish.csv")
    loglength = log_data(length)
    logweight = log_data(weight)

    ### Variable Preparation Block ###
    
    LENGTH = prepare(length)
    WEIGHT = prepare(weight)
    LOGLENGTH = prepare(loglength)
    LOGWEIGHT = prepare(logweight)

    ### Regression Block ###
    
    log_model, log_linear_pred = train_linear_model(LOGLENGTH,LOGWEIGHT)
    normal_model, normal_linear_pred = train_linear_model(LENGTH, WEIGHT)
    POLY_LENGTH, POLY_WEIGHT = train_polynomial_model(LENGTH, WEIGHT)

    ### Scatter Plot Block ###
    
    prediction_scatter_graph("Log Length (log(mm))", "Log Weight (log(g))", LOGLENGTH, LOGWEIGHT, LOGLENGTH, log_linear_pred)
    prediction_scatter_graph("Length (mm)", "Weight (g)", LENGTH, WEIGHT, LENGTH, normal_linear_pred)
    prediction_scatter_graph("Length (mm)", "Weight (g)", LENGTH, WEIGHT, POLY_LENGTH, POLY_WEIGHT)

    ### Density Plot Block ###
    
    do_density_graph("Length (mm)", LENGTH)
    do_density_graph("Weight (g)", WEIGHT)

    ### Output File Block ###

    output_list = combine_list(length, weight, loglength, logweight)
    output(output_list, ["Length", "Weight", "Log Length", "Log Weight"])

    ### Terminal Output Block ###

    r_squared = log_model.score(LOGLENGTH, LOGWEIGHT)
    print(f"\n\nUSEFUL DATA:\nlog/log Slope: {log_model.coef_[0][0]}\nlog/log Intercept: {log_model.intercept_[0]}\nlog/log Alpha: {math.exp(log_model.intercept_[0])}\nlog/log R^2: {r_squared}")
    
main()
