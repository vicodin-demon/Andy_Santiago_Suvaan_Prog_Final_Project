import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import math 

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
                if x <= 0 or y <= 0: #Skips negative integers or zero 
                    continue
                x_list.append(x) 
                y_list.append(y)

    except FileNotFoundError: 
        print("The file does not exist")
            return 
    return x_list,y_list 

def log_data(x): 

    """ 
    Take Natural Logarithm of every value.
    Used to make Fork Length and Weight relationship linear
    """

    log_list=[] 
    for i in x: 
        value=math.log[i]
        log_list.append(value)
