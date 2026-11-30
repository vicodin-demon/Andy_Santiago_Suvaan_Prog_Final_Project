import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

def prepare(variable): 
    
    """ Convert a 1D variable list into a 2D numpy array """
    
    Z = np.array(variable)
    Z = Z.reshape(-1,1)
    
    return Z

def train_linear_model(X, Y): # Use log(length) as X and log(weight) as Y

    """ Use two numpy arrays to train a linear regression, which allows to calculate the slope and intercept, as well as a predictions model that can be plotted """
    
    model = LinearRegression()
    model.fit(X, Y) # This makes the model learn on X and Y

    linear_predictions = model.predict(X) 
    # Making a predictions model that can be used to plot the linear regression

    return linear_predictions 

def train_polynomial_model(X, Y): # Use length as X and weight as Y

    """ Use two numpy arrays to train a polynomial regression, which allows to calculate the coefficients (b0, b1, b2) as well as a predictions model that can be plotted """ 

    poly = PolynomialFeatures(degree = 2, include_bias = False)

    X_poly = poly.fit_transform(X) # Transform linear X data into polynomial X data 
    
    model = LinearRegression()
    model.fit(X_poly, Y) # Fitting poly data in a lin. regression -> model learns a poly regression 

    X_smooth = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
    X_smooth_poly = poly.transform(X_smooth)
    Y_smooth = model.predict(X_smooth_poly) # Creating smooth predictions model that can be plotted 

    poly_predictions = (X_smooth_poly, Y_smooth)

    return poly_predictions 