#################################################################################
#### PLEASE READ ALL COMMENTS BELOW AND MAKE SURE YOU FOLLOW MY INSTRUCTIONS ####
#################################################################################

# This is the skeleton program 'NegSelTraining.py' around which you should build your implementation.

# The training set should be in a file 'self_training.txt' (in the same folder as this program).

# The output is a detector set that is in the file 'detector_<timestamp>.txt' where '<timestamp>' is a timestamp
# so that you do not overwrite previously produced detector sets. You can always rename these files. However,
# do not tamper with these files in any other way.

# In summary, it is assumed that 'NegSelTraining.py' and 'self_training.txt' are in the same folder
# and that the file containing the detector set is written in this folder.

# As regards the four values to be entered below
# - make sure that no comments are inserted after you have entered the values
# - make sure that 'username' is lower-case
# - make sure that the first two values appear within double quotes
# - make sure that the type of 'threshold' is int or float
# - make sure that the type of 'num_detectors' is int.

# Ensure that your implementation works for data of *general* dimension n and not just for the
# particular dimension of the given data sets!

##############################
#### ENTER YOUR USER-NAME ####
##############################

username = "gljd44"

###############################################################
#### ENTER THE CODE FOR THE ALGORITHM YOU ARE IMPLEMENTING ####
###############################################################

alg_code = "VD"

#####################################################################################################################
#### ENTER THE THRESHOLD: IF YOU ARE IMPLEMENTING VDETECTOR THEN SET THE THRESHOLD AS YOUR CHOICE OF SELF-RADIUS ####
#####################################################################################################################

threshold = 0.009

######################################################
#### ENTER THE INTENDED SIZE OF YOUR DETECTOR SET ####
######################################################

num_detectors = 600

################################################################
#### DO NOT TOUCH ANYTHING BELOW UNTIL I TELL YOU TO DO SO! ####
####      THIS INCLUDES IMPORTING ADDITIONAL MODULES!       ####
################################################################

import time
import os.path
import random
import math
import sys
    
def get_a_timestamp_for_an_output_file():
    local_time = time.asctime(time.localtime(time.time()))
    timestamp = local_time[4:7] + local_time[8:10] + local_time[11:13] + local_time[14:16] + local_time[17:19]
    timestamp = timestamp.replace(" ", "0") 
    return timestamp

def read_points_only(f, point_length, num_points, file):
    list_of_points = []
    count = 0
    error = []
    the_line = f.readline()
    while the_line != "":
        points = the_line.split("[")
        points.pop(0)
        how_many = len(points)
        for i in range(0, how_many):
            if points[i][len(points[i]) - 1] == ",":
                points[i] = points[i][0:len(points[i]) - 2]
            elif points[i][len(points[i]) - 1] == "\n":
                points[i] = points[i][0:len(points[i]) - 3]
            else:
                points[i] = points[i][0:len(points[i]) - 1]
            split_point = points[i].split(",")
            if len(split_point) != point_length:
                error.append("\n*** error: point {0} has the wrong number of components\n".format(i + 1))
                return list_of_points, error
            numeric_point = []
            for j in range(0, point_length):
                numeric_point.append(float(split_point[j]))
            list_of_points.append(numeric_point[:])
            count = count + 1
        the_line = f.readline()
    if count != num_points:
        error.append("\n*** error: there should be {0} points in {1} but there are {2}\n".format(num_points, file, count))
    return list_of_points, error
 
location_of_self = "self_training.txt"

if not os.path.exists(location_of_self):
    print("\n*** error: {0} does not exist\n".format(location_of_self))
    sys.exit()

f = open(location_of_self, "r")

self_or_non_self = f.readline()
if self_or_non_self != "Self\n":
    print("\n*** error: the file " + location_of_self + " is not denoted as a Self-file\n")
    f.close()
    sys.exit()
dim = f.readline()
length_of_dim = len(dim)
dim = dim[len("n = "):length_of_dim - 1]
n = int(dim)
num_points = f.readline()
length_of_num_points = len(num_points)
num_points = num_points[len("number of points = "):length_of_num_points - 1]
Self_num_points = int(num_points)

list_of_points, error = read_points_only(f, n, Self_num_points, location_of_self)
Self = list_of_points[:]

f.close()

if error != []:
    length = len(error)
    for i in range(0, length):
        print(error[i])
    sys.exit()

detectors = []

start_time = time.time()

intended_num_detectors = num_detectors

#########################################################################################
#### YOU SHOULDN'T HAVE TOUCHED *ANYTHING* UP UNTIL NOW APART FROM SUPPLYING VALUES  ####
#### FOR 'username', 'alg_code', 'threshold' and 'num_detectors' AS REQUESTED ABOVE. ####
####                        NOW READ THE FOLLOWING CAREFULLY!                        ####
#########################################################################################

# The training data has now been read with the following reserved variables:
#   - 'n' = the dimension of the points in the training set                 int
#   - 'threshold' = the threshold or self-radius, as appropriate            int or float
#   - 'Self_num_points' = the number of points in the training set
#   - 'Self' = the list of points in the training set.
# These are reserved variables and their names should not be changed.

# You also have the reserved variables
#   - 'user_name', 'alg_code', 'threshold', 'num_detectors', 'intended_num_detectors' and 'start_time'.
# Remember: if 'alg_code' = 'VD' then 'threshold' denotes your chosen self-radius.

# You need to initialize any other parameters (if you are implementing 'Real-valued Negative Selection'
# or 'VDetector') yourself in your code below.

# The list of detectors that your code generates needs to be stored in the variable 'detectors'.
# This is a reserved variable and has just been initialized as empty above. You need to ensure that
# your computed detector set is stored in 'detectors' as a list of points, i.e., as a list of lists-of-
# floats-of-length-'n' for NS and RV and 'n' + 1 for VD (remember: a detector for VD is a point plus
# its individual radius - see Lecture 4).

# FOR ALL OF THE RESERVED VARIABLES BELOW, YOU MUST ENSURE THAT ON TERMINATION THE TYPE
# OF THE RESPECTIVE VARIABLE IS AS SHOWN.

#  - 'n'                int
#  - 'threshold'        int or float

# Finally, if you choose to use numpy then import it below (and don't forget to ensure that 
# variables are of the correct type on termination).

###########################################
#### NOW YOU CAN ENTER YOUR CODE BELOW ####
###########################################

import numpy as np
from itertools import product


counterT1 = 0
c0 = 0.8 # expected coverage rate for detectors
c1 = 0.99 # expected coverage rate training set
endFlag = False

hypercubeCentres = []

##################################################################################################
cube = 2**n
n_bins = 1

pts = list(range(0,cube,n_bins)) + [cube]
# print(pts)
pairs = list(zip(pts[:-1],pts[1:]))
# print(pairs)


for p1 in product( *([pairs]*n) ):
    # print("Subcube:")
    subcube = []
    divVal = 0
    for p2 in product(*p1):
        p22 = list(p2)
        divVal = [x / (2**n) for x in p22]
        # print(divVal)
        subcube.append(divVal)

    # print(subcube)

    centroid = np.mean(subcube, axis=0)
    # print(centroid)

    hypercubeCentres.append(centroid)

# code adapted from https://stackoverflow.com/questions/72970441/finding-the-coordinates-of-cubes-or-hypercubes-in-n-dimensional-space-using-nump
##################################################################################################
minDistances = []
newHCC = []
secMinDistances = []
secMin = []
for centroid in hypercubeCentres:
    low = math.inf
    secondLow = math.inf
    for s in Self:
        # print('s ' ,s)
        distHCCS = np.linalg.norm(centroid-s)

        if distHCCS < low:
            low = distHCCS
        
        if distHCCS > low and distHCCS < secondLow:
            secondLow = distHCCS
            secLowS = s
    
    if low > 0.07:
        minDistances.append(low)
        secMinDistances.append(secondLow)
        secMin.append(secLowS)
        newHCC.append(centroid)

print(len(secMinDistances))
print(len(newHCC))

hypercubeCentres = newHCC


while (len(detectors) < num_detectors):

    counterT0 = 0
    phase1Flag = False

    while phase1Flag == False:

        if len(hypercubeCentres) > 0:
            x = hypercubeCentres[-1]
            hypercubeCentres = hypercubeCentres[:-1]
        else:
            # endFlag = True
            # shape = (1, n)
            x = np.random.rand(1,n)
            # print(x)
            
        r = math.inf
        phase1Flag = True

        # print(detectors)
        for d in detectors:
            
            # print('x = ', x, 'd = ', d)
            # print(d)
            dPoints = d[0:n]
            distXD = np.linalg.norm(x-dPoints)

            if distXD <= d[n]:
                # new detector centre is within radius of another detector
                counterT0 += 1
                # print('counterT0 ', counterT0, 'other ', (1 / (1-c0)))
                if counterT0 >= (1 / (1-c0)):
                    #OUTPUT DETECTORS, END
                    endFlag = True
                    print('in the middle')
                    break

                phase1Flag = False
                break
        
        if endFlag:
            break

    if endFlag:
        break

    for s in Self:
        # print('s ' ,s)
        distXS = np.linalg.norm(x-s)
        # print('distXS ', distXS)
        
        if ((distXS - threshold) < r):
            # print('distXS ', distXS)
            # print('good')
            r = distXS - threshold
            # if r < threshold and r > 0:
            #     print('this is a problem ', s, x, r)
        
    
    
    # print('r = ', r)
    
    
    if r > threshold:
        # print('DETECTORS ', detectors)
        # print(x)
        
        xr = np.append(x, [r])
        # print(xr)
        
        detectors.append(xr)
        # print('ADDED ', xr)
        # print('DETECTORS ', detectors)
        if len(secMinDistances) > 0:
            apolloR = (secMinDistances[-1] - r) / 2
            
            apolloCentre = secMin[-1] + apolloR
            
            apolloCR = np.append(apolloCentre, [abs(apolloR)])
            # print(apolloR)
            detectors.append(apolloCR)
            secMinDistances = secMinDistances[:-1]
        
    else:
        counterT1 +=1
        # print('counterT1 ', counterT1)
        # print('counterT1 ', counterT1, 'other ', (1 / (1-c1)))
    
    
    if counterT1 >= (1 / (1 - c1)):
        #OUTPUT DETECTORS, END
        print('at the end')
        break
    

# OVERLAP AND COVERAGE PRUNING??
# print(len(detectors))

# pruned_detectors = []
# for i, d1 in enumerate(detectors):
#     redundant = False
#     for j, d2 in enumerate(detectors):
#         if i != j:
#             dist = np.linalg.norm(d1[0:n] - d2[0:n])
#             if dist < (d1[n] + d2[n] - 0.05):  # Overlapping detectors
#                 redundant = True
#                 break
#     if not redundant:
#         pruned_detectors.append(d1)

# detectors = pruned_detectors


# detectors = np.array(detectors)
# sorted_indices = np.argsort(detectors[:, n])

# # Use the indices to sort the array
# sorted_array = detectors[sorted_indices]

# # print(sorted_array)

# sorted_array = sorted_array[-8:]
# # print(sorted_array)

# detectors = sorted_array

#OUTPUT DETECTORS

# print(detectors)
print(len(detectors))




























#########################################################
#### YOU SHOULD HAVE NOW FINISHED ENTERING YOUR CODE ####
####     DO NOT TOUCH ANYTHING BELOW THIS COMMENT    ####
#########################################################

# At this point in the execution, you should have computed
# - the list 'detectors' of your detector set.

now_time = time.time()
training_time = round(now_time - start_time, 1)

timestamp = get_a_timestamp_for_an_output_file()
detector_set_location = "detector_" + timestamp + ".txt"

f = open(detector_set_location, "w")

f.write("username = {0}\n".format(username))
f.write("detector set\n")
f.write("algorithm code = {0}\n".format(alg_code))
f.write("dimension = {0}\n".format(n))
if alg_code != "VD":
    f.write("threshold = {0}\n".format(threshold))
else:
    f.write("self-radius = {0}\n".format(threshold))
num_detectors = len(detectors)
f.write("number of detectors = {0} (from an intended number of {1})\n".format(num_detectors, intended_num_detectors))
f.write("training time = {0}\n".format(training_time))
detector_length = n
if alg_code == "VD":
    detector_length = n + 1
for i in range(0, num_detectors):
    f.write("[")
    for j in range(0, detector_length):
        if j != detector_length - 1:
            f.write("{0},".format(detectors[i][j]))
        else:
            f.write("{0}]".format(detectors[i][j]))
            if i == num_detectors - 1:
                f.write("\n")
            else:
                f.write(",\n")
f.close()

print("detector set saved as {0}\n".format(detector_set_location))















    
