#################################################################################
#### PLEASE READ ALL COMMENTS BELOW AND MAKE SURE YOU FOLLOW MY INSTRUCTIONS ####
#################################################################################

# This is the skeleton program 'NatAlgReal.py' around which you should build your implementation.
# Please read through this program and follow the instructions given.

# There are no input or output files, with the results printed to the standard output.

# As regards the two values to be entered below
# - make sure that the first two values appear within double quotes
# - make sure that 'username' is lower-case
# - make sure that no comments are inserted after you have entered the values.

# Ensure that your implementation works for *arbitrary* hard-coded functions of arbitrary
# dimension and arbitrary min- and max-ranges!

##############################
#### ENTER YOUR USER-NAME ####
##############################

username = "gljd44"

###############################################################
#### ENTER THE CODE FOR THE ALGORITHM YOU ARE IMPLEMENTING ####
###############################################################

alg_code = "CS"

################################################################
#### DO NOT TOUCH ANYTHING BELOW UNTIL I TELL YOU TO DO SO! ####
####      THIS INCLUDES IMPORTING ADDITIONAL MODULES!       ####
################################################################

import time
import random
import math
import sys
import os
import datetime

def compute_f(point):
    f = -1 * math.sin(point[0])*math.sqrt(point[0]) * math.sin(point[1])*math.sqrt(point[1]) * \
        math.sin(point[2])*math.sqrt(point[2]) * math.sin(point[3])*math.sqrt(point[3])
    return f

n = 4

min_range = [0, 0, 0, 0]
max_range = [10, 10, 10, 10]

start_time = time.time()

#########################################################################################
#### YOU SHOULDN'T HAVE TOUCHED *ANYTHING* UP UNTIL NOW APART FROM SUPPLYING VALUES  ####
####                 FOR 'username' and 'alg_code' AS REQUESTED ABOVE.               ####
####                        NOW READ THE FOLLOWING CAREFULLY!                        ####
#########################################################################################

# The function 'f' is 'n'-dimensional and you are attempting to MINIMIZE it.
# To compute the value of 'f' at some point 'point', where 'point' is a list of 'n' integers or floats,
# call the function 'compute_f(point)'.
# The ranges for the values of the components of 'point' are given above. The lists 'min_range' and
# 'max_range' above hold the minimum and maximum values for each component and you should use these
# list variables in your code.

# On termination your algorithm should be such that:
#   - the reserved variable 'min_f' holds the minimum value that you have computed for the
#     function 'f' 
#   - the reserved variable 'minimum' is a list of 'n' entries (integer or float) holding the point at which
#     your value of 'min_f' is attained.

# Note that the variables 'username', 'alg_code', 'f', 'point', 'min_f', 'n', 'min_range', 'max_range' and
# 'minimum' are all reserved.

# FOR THE RESERVED VARIABLES BELOW, YOU MUST ENSURE THAT ON TERMINATION THE TYPE
# OF THE RESPECTIVE VARIABLE IS AS SHOWN.

#  - 'min_f'                int or float
#  - 'minimum'              list of int or float

# You should ensure that your code works on any function hard-coded as above, using the
# same reserved variables and possibly of a dimension different to that given above. I will
# run your code with a different such function/dimension to check that this is the case.

# The various algorithms all have additional parameters (see the lectures). These parameters
# are detailed below and are referred to using the following reserved variables.
#
# AB (Artificial Bee Colony)
#   - 'n' = dimension of the optimization problem       int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of employed bees / food sources      int
#   - 'M' = number of onlooker bees                     int
#   - 'lambbda' = limit threshold                       float or int
#
# FF (Firefly)
#   - 'n' = dimension of the optimization problem       int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of fireflies                         int
#   - 'lambbda' = light absorption coefficient          float or int
#   - 'alpha' = scaling parameter                       float or int
#
# CS (Cuckoo Search)
#   - 'n' = dimension of optimization problem           int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of nests                             int
#   - 'p' = fraction of local flights to undertake      float or int
#   - 'q' = fraction of nests to abandon                float or int
#   - 'alpha' = scaling factor for Levy flights         float or int
#   - 'beta' = parameter for Mantegna's algorithm       float or int
#
# WO (Whale Optimization)
#   - 'n' = dimension of optimization problem           int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of whales                            int
#   - 'b' = spiral constant                             float or int
#
# BA (Bat)
#   - 'n' = dimension of optimization problem           int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of bats                              int
#   - 'sigma' = scaling factor                          float or int
#   - 'f_min' = minimum frequency                       float or int
#   - 'f_max' = maximum frequency                       float or int

# These are reserved variables and need to be treated as such, i.e., use these names for these
# parameters and don't re-use the names. Don't forget to ensure that on termination all the above
# variables have the stated type. In particular, if you use specific numpy types then you'll need
# to ensure that they are changed prior to termination (this is checked).

# INITIALIZE THE ACTUAL PARAMETERS YOU USE FOR YOUR ALGORITHM BELOW. ENSURE THAT YOU INITIALIZE
# *ALL* OF THE PARAMETERS REQUIRED APPROPRIATELY (SEE ABOVE) FOR YOUR CHOSEN ALGORITHM.

# In summary, before you input the bulk of your code, ensure that you:
# - import any (legal) modules you wish to use in the space provided below 
# - initialize your parameters in the space provided below
# - ensure that reserved variables have the correct type on termination.

###########################################
#### NOW YOU CAN ENTER YOUR CODE BELOW ####
###########################################
####################################################
#### FIRST IMPORT ANY MODULES IMMEDIATELY BELOW ####
####################################################

# import math
import numpy as np
import copy





##########################################################
#### NOW INITIALIZE YOUR PARAMETERS IMMEDIATELY BELOW ####
##########################################################

# CS (Cuckoo Search)
#   - 'n' = dimension of optimization problem           int
#   - 'num_cyc' = number of cycles to iterate           int
#   - 'N' = number of nests                             int
#   - 'p' = fraction of local flights to undertake      float or int
#   - 'q' = fraction of nests to abandon                float or int
#   - 'alpha' = scaling factor for Levy flights         float or int
#   - 'beta' = parameter for Mantegna's algorithm       float or int

num_cyc = 3400
N = 200
p = 0.25
q = 0.5
alpha = (max(max_range) - min(min_range)) / 100
beta = 1.5

popu = []
t = 1
floorpn = math.floor(p * N)
floorqn = math.floor(q * N)

sigmaSqu = ((math.gamma(1 + beta) * math.sin((math.pi * beta) / 2))
            /
            (beta*math.gamma((1 + beta)/2) * 2**((beta-1) / 2))
            )**(1/beta)

mu = 0
sigma = 0.00001


###########################################
#### NOW INCLUDE THE REST OF YOUR CODE ####
###########################################

# generate a population of N nests (solutions) - faster version
popu = [[np.random.uniform(min_range, max_range, size=n), 0] for _ in range(N)]
for i in range(N):
    popu[i][1] = compute_f(popu[i][0]) + 100

# generate a population of N nests (solutions) - slower version
# for i in range(N):
#     xi = np.random.uniform(min_range, max_range, size = n)

#     fitnessxi = compute_f(xi) + 100

#     popu.append([xi, fitnessxi])

# ###############################################################################################################################
# uncomment the following section of code to use the chaotic sequence version of my cuckoo algorithm
# you will also need to comment out the faster version of population generation above

# generation of a population using a chaotic sequence
# starter = np.random.uniform(0, 1, size=n)
# cc = np.array([starter])
# rangeOf = np.array(max_range) - np.array(min_range)

# for i in range(N):
#     zeros = all(element == 0 for element in cc[i])
#     if zeros == True:
#         np.append(cc, 0)
#     else:
#         res = (1/cc[i]) - np.floor(1/cc[i])
#         cc = np.append(cc, [res], axis=0)
    
#     pos = min_range + (rangeOf * cc[i])

#     fit = compute_f(pos) + 100

#     popu.append([pos, fit])

# creating a seed for the chaotic sequence used to determine the value of alpha
# starterAlpha = np.random.uniform(0, 1)
# ccAlpha = np.array([0, starterAlpha])

# creating a seed for the chaotic sequence used to determine the value used in the first instance of bounds handling
# starterBound = np.random.uniform(0, 1, size=n)
# zArr = np.zeros(n)
# ccBound = np.array([zArr, starterBound])

# creating a seed for the chaotic sequence used to determine the value used in the second instance of bounds handling
# starterBound2 = np.random.uniform(0, 1, size=n)
# ccBound2 = np.array([zArr, starterBound2])

# end of chaotic sequence code 
# ###############################################################################################################################

while t <= num_cyc:
    alphaT = alpha / math.sqrt(t)

    # ###############################################################################################################################
    # uncomment the following code to use the chaotic sequence for generating alpha values
    # you will also need to comment the alphaT equation above
    # if ccAlpha[t] == 0:
    #     np.append(ccAlpha, 0)
    # else:
    #     res = (1/ccAlpha[t]) - np.floor(1/ccAlpha[t])
    #     ccAlpha = np.append(ccAlpha, [res], axis=0)
    
    # if ccAlpha[t] > 0.3:
    #     alphaT = 0.3
    # elif ccAlpha[t] < 0.1:
    #     alphaT = 0.1
    # else:
    #     alphaT = ccAlpha[t]

    # end of chaotic sequence alpha generation
    # ###############################################################################################################################

    for i in range(N):
        # compute levy flight
        U = np.random.normal(0, sigmaSqu)
        V = np.random.normal(0, 1)

        s = U / (abs(V)**(1/beta))

        randi = np.random.randint(0,n)
        yi = copy.deepcopy(popu[i])

        yi[0][randi] += (alphaT * s)
        # check for out of bounds

        # ###############################################################################################################################
        # uncomment the following code to use the chaotic bound checking
        # you will also need to comment out the for loop directly below the section
        # zeros = all(element == 0 for element in ccBound[t])

        # if zeros == True:
        #     np.append(ccBound, 0)
        # else:
        #     res = (1/ccBound[t]) - np.floor(1/ccBound[t])
        #     ccBound = np.append(ccBound, [res], axis=0)

        # lessMin = False
        # greatMax = False
        # for i in range(n):
        #     if yi[0][i] < min_range[i]:
        #         lessMin = True
            
        #     if yi[0][i] > max_range[i]:
        #         greatMax = True

        
        # if lessMin == True:
        #     yi[0] = min_range + (rangeOf * ccBound[t])
        
        # if greatMax == True:
        #     yi[0] = min_range + (rangeOf * ccBound[t])

        # end of chaotic bound checking
        # ###############################################################################################################################
        
        for k in range(n):
            if yi[0][k] < min_range[k]:
                yi[0][k] = min_range[k]
            elif yi[0][k] > max_range[k]:
                yi[0][k] = max_range[k]
        
        yi[1] = compute_f(yi[0]) + 100
        if yi[1] < popu[i][1]:
            popu[i] = yi
        
    # sort the population by fitness and take the best proportion (perform a proportion of local flights)
    popu.sort(key=lambda x: x[1])
    nestFraction = popu[:floorpn]

    for j in range(len(nestFraction)):
        # ###############################################################################################################################
        # uncomment the following code to use a levy flight as the local walk
        # you will also need to comment out thr np.random.normal statement below this section
        # compute levy flight
        # U = np.random.normal(0, sigmaSqu)
        # V = np.random.normal(0, 1)

        # s = U / (abs(V)**(1/beta))

        # end of section
        # ###############################################################################################################################
        s = np.random.normal(mu, sigma)

        randj = np.random.randint(0,n)

        yij = copy.deepcopy(nestFraction[j])
        
        yij[0][randj] += (alphaT * s)

        # ###############################################################################################################################
        # uncomment the following code to use the chaotic bound checking
        # you will also need to comment out the for loop directly below the section

        # check for out of bounds
        # zeros = all(element == 0 for element in ccBound2[t])

        # if zeros == True:
        #     np.append(ccBound2, 0)
        # else:
        #     res = (1/ccBound2[t]) - np.floor(1/ccBound2[t])
        #     ccBound2 = np.append(ccBound2, [res], axis=0)
        

        # lessMin = False
        # greatMax = False

        # for i in range(n):
        #     if yij[0][i] < min_range[i]:
        #         lessMin = True
            
        #     if yij[0][i] > max_range[i]:
        #         greatMax = True

        # if lessMin == True:
        #     yij[0] = min_range + (rangeOf * ccBound2[t])
        # elif greatMax == True:
        #     yij[0] = min_range + (rangeOf * ccBound2[t])

        # end of chaotic bound checking
        # ###############################################################################################################################

        for k in range(n):
            if yij[0][k] < min_range[k]:
                yij[0][k] = min_range[k]
            elif yij[0][k] > max_range[k]:
                yij[0][k] = max_range[k]
        

        yij[1] = compute_f(yij[0]) + 100
        if yij[1] < nestFraction[j][1]:
            popu[j] = yij
        
        
    # sort the population by fitness and take the best proportion (abandon a proportion of nests)
    popu.sort(key = lambda x: x[1])
    popu = popu[:N - floorqn]

    for i in range(floorqn):
        xi = np.random.uniform(min_range, max_range, size = n)

        fitnessxi = compute_f(xi) + 100

        popu.append([xi, fitnessxi])

    midTime = time.time() - start_time

    if midTime > 9.8:
        break

    t += 1

popu.sort(key = lambda x: x[1])

min_f = popu[0][1]
minimum = list(popu[0][0])

























    

#########################################################
#### YOU SHOULD HAVE NOW FINISHED ENTERING YOUR CODE ####
####     DO NOT TOUCH ANYTHING BELOW THIS COMMENT    ####
#########################################################

# At this point in the execution, you should have computed your minimum value for the function 'f' in the
# variable 'min_f' and the variable 'minimum' should hold a list containing the values of the point 'point'
# for which function 'f(point)' attains your minimum.

now_time = time.time()
elapsed_time = round(now_time - start_time, 1)

error = []

try:
    n
    try:
        y = n
    except:
        error.append("*** error: 'n' has not been initialized")
        n = -1
except:
    error.append("*** error: the variable 'n' does not exist\n")
    n = -1
try:
    num_cyc
    try:
        y = num_cyc
    except:
        error.append("*** error: 'num_cyc' has not been initialized")
        num_cyc = -1
except:
    error.append("*** error: the variable 'num_cyc' does not exist")
    num_cyc = -1

if alg_code == "AB":
    try:
        N
        try:
           y = N
        except:
            error.append("*** error: 'N' has not been initialized")
            N = -1
    except:
        error.append("*** error: the variable 'N' does not exist")
        N = -1
    try:
        M
        try:
           y = M
        except:
            error.append("*** error: 'M' has not been initialized")
            M = -1
    except:
        error.append("*** error: the variable 'M' does not exist")
        M = -1
    try:
        lambbda
        try:
           y = lambbda
        except:
            error.append("*** error: 'lambbda' has not been initialized")
            lambbda = -1
    except:
        error.append("*** error: the variable 'lambbda' does not exist")
        lambbda = -1
if alg_code == "FF":
    try:
        N
        try:
           y = N
        except:
            error.append("*** error: 'N' has not been initialized")
            N = -1
    except:
        error.append("*** error: the variable 'N' does not exist")
        N = -1
    try:
        alpha
        try:
           y = alpha
        except:
            error.append("*** error: 'alpha' has not been initialized")
            alpha = -1
    except:
        error.append("*** error: the variable 'alpha' does not exist")
        alpha = -1
    try:
        lambbda
        try:
           y = lambbda
        except:
            error.append("*** error: 'lambbda' has not been initialized")
            lambbda = -1
    except:
        error.append("*** error: the variable 'lambbda' does not exist")
        lambbda = -1
if alg_code == "CS":
    try:
        N
        try:
           y = N
        except:
            error.append("*** error: 'N' has not been initialized")
            N = -1
    except:
        error.append("*** error: the variable 'N' does not exist")
        N = -1
    try:
        p
        try:
           y = p
        except:
            error.append("*** error: 'p' has not been initialized")
            p = -1
    except:
        error.append("*** error: the variable 'p' does not exist")
        p = -1
    try:
        q
        try:
           y = q
        except:
            error.append("*** error: 'q' has not been initialized")
            q = -1
    except:
        error.append("*** error: the variable 'q' does not exist")
        q = -1
    try:
        alpha
        try:
           y = alpha
        except:
            error.append("*** error: 'alpha' has not been initialized")
            alpha = -1
    except:
        error.append("*** error: the variable 'alpha' does not exist")
        alpha = -1
    try:
        beta
        try:
           y = beta
        except:
            error.append("*** error: 'beta' has not been initialized")
            beta = -1
    except:
        error.append("*** error: the variable 'beta' does not exist")
        beta = -1
if alg_code == "WO":
    try:
        N
        try:
           y = N
        except:
            error.append("*** error: 'N' has not been initialized")
            N = -1
    except:
        error.append("*** error: the variable 'N' does not exist")
        N = -1
    try:
        b
        try:
           y = b
        except:
            error.append("*** error: 'b' has not been initialized")
            b = -1
    except:
        error.append("*** error: the variable 'b' does not exist")
        b = -1
if alg_code == "BA":
    try:
        sigma
        try:
           y = sigma
        except:
            error.append("*** error: 'sigma' has not been initialized")
            sigma = -1
    except:
        error.append("*** error: the variable 'sigma' does not exist")
        sigma = -1
    try:
        f_max
        try:
           y = f_max
        except:
            error.append("*** error: the variable 'f_max' has not been initialized")
            f_max = -1
    except:
        error.append("*** error: the variable 'f_max' does not exist")
        f_max = -1
    try:
        f_min
        try:
           y = f_min
        except:
            error.append("*** error: 'f_min' has not been initialized")
            f_min = -1
    except:
        error.append("*** error: the variable 'f_min' does not exist")
        f_min = -1

if type(n) != int:
    error.append("*** error: 'n' is not an integer: it is {0} and it has type {1}".format(n, type(n)))
if type(num_cyc) != int:
    error.append("*** error: 'num_cyc' is not an integer: it is {0} and it has type {1}".format(num_cyc, type(num_cyc)))

if alg_code == "AB":
    if type(N) != int:
        error.append("*** error: 'N' is not an integer: it is {0} and it has type {1}".format(N, type(N)))
    if type(M) != int:
        error.append("*** error: 'M' is not an integer: it is {0} and it has type {1}".format(M, type(M)))
    if type(lambbda) != int and type(lambbda) != float:
        error.append("*** error: 'lambbda' is not an integer or a float: it is {0} and it has type {1}".format(lambbda, type(lambbda)))

if alg_code == "FF":
    if type(N) != int:
        error.append("*** error: 'N' is not an integer: it is {0} and it has type {1}".format(N, type(N)))
    if type(lambbda) != int and type(lambbda) != float:
        error.append("*** error: 'lambbda' is not an integer or a float: it is {0} and it has type {1}".format(lambbda, type(lambbda)))
    if type(alpha) != int and type(alpha) != float:
        error.append("*** error: 'alpha' is not an integer or a float: it is {0} and it has type {1}".format(alpha, type(alpha)))

if alg_code == "CS":
    if type(N) != int:
        error.append("*** error: 'N' is not an integer: it is {0} and it has type {1}".format(N, type(N)))
    if type(p) != int and type(p) != float:
        error.append("*** error: 'p' is not an integer or a float: it is {0} and it has type {1}".format(p, type(p)))
    if type(q) != int and type(q) != float:
        error.append("*** error: 'q' is not an integer or a float: it is {0} and it has type {1}".format(q, type(q)))
    if type(alpha) != int and type(alpha) != float:
        error.append("*** error: 'alpha' is not an integer or a float: it is {0} and it has type {1}".format(alpha, type(alpha)))
    if type(beta) != int and type(beta) != float:
        error.append("*** error: 'beta' is not an integer or a float: it is {0} and it has type {1}".format(beta, type(beta)))

if alg_code == "WO":
    if type(N) != int:
        error.append("*** error: 'N' is not an integer: it is {0} and it has type {1}\n".format(N, type(N)))
    if type(b) != int and type(b) != float:
        error.append("*** error: 'b' is not an integer or a float: it is {0} and it has type {1}".format(b, type(b)))

if alg_code == "BA":
    if type(sigma) != int and type(sigma) != float:
        error.append("*** error: 'sigma' is not an integer or a float: it is {0} and it has type {1}".format(sigma, type(sigma)))
    if type(f_min) != int and type(f_min) != float:
        error.append("*** error: 'f_min' is not an integer or a float: it is {0} and it has type {1}".format(f_min, type(f_min)))
    if type(f_max) != int and type(f_max) != float:
        error.append("*** error: 'f_max' is not an integer or a float: it is {0} and it has type {1}".format(f_max, type(f_max)))

if type(min_f) != int and type(min_f) != float:
    error.append("*** error: there is no real-valued variable 'min_f'")
if type(minimum) != list:
    error.append("*** error: there is no tuple 'minimum' giving the minimum point")
elif type(n) == int and len(minimum) != n:
    error.append("*** error: there is no {0}-tuple 'minimum' giving the minimum point; you have a {1}-tuple".format(n, len(minimum)))
elif type(n) == int:
    for i in range(0, n):
        if not "int" in str(type(minimum[i])) and not "float" in str(type(minimum[i])):
            error.append("*** error: the value for component {0} (ranging from 1 to {1}) in the minimum point is not numeric\n".format(i + 1, n))

if error != []:
    print("\n*** ERRORS: there were errors in your execution:")
    length = len(error)
    for i in range(0, length):
        print(error[i])
    print("\n Fix these errors and run your code again.\n")
else:
    print("\nYou have found a minimum value of {0} and a minimum point of {1}.".format(min_f, minimum))
    print("Your elapsed time was {0} seconds.\n".format(elapsed_time))
    
