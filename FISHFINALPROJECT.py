import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

def prepare(variable): 
    
    """ Convert a 1D variable list into a 2D numpy array """
    
    Z = np.array(variable)
    Z = Z.reshape(-1,1)
    
    return Z

def train_linear_model(X, Y): # Use log(length) as X and log(weight) as Y

    """ Use two numpy arrays to train a linear regression, which allows to calculate the slope, as well as a predictions model that can be plotted """
    
    model = LinearRegression()
    model.fit(X, Y) # This makes the model learn on X and Y

    m  = float(model.coef_[0][0])

    linear_predictions = model.predict(X) 
    # Making a predictions model that can be used to plot the linear regression

    return (m,linear_predictions) 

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

def main(): 
    # length, weight, loglength, logweight 
    length, weight = read_func("RGCT and Drought.Fish.csv")
    loglength = log_data(length)
    logweight = log_data(weight)
    
    LENGTH = prepare(length)
    WEIGHT = prepare(weight)
    LOGLENGTH = prepare(loglength)
    LOGWEIGHT = prepare(logweight)
    
    log_slope, log_linear_model = train_linear_model(LOGLENGTH,LOGWEIGHT)
    normal_slope, normal_linear_model = train_linear_model(LENGTH, WEIGHT)
    POLY_LENGTH, POLY_WEIGHT = train_polynomial_model(LENGTH, WEIGHT)
    
    predictions_scatter_graph("Log Length (log(mm))", "Log Weight (log(g))", LOGLENGTH, LOGWEIGHT, log_linear_model)
    predictions_scatter_graph("Length (mm)", "Weight (g)", LENGTH, WEIGHT, normal_linear_model)
    predictions_scatter_graph("Length (mm)", "Weight (g)", POLY_LENGTH, WEIGHT, POLY_WEIGHT)
    
    do_density_graph("Length (mm)", LENGTH)
    do_density_graph("Weight (g)", WEIGHT)

    ## Output Function ##