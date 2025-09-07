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

threshold = 0.01

######################################################
#### ENTER THE INTENDED SIZE OF YOUR DETECTOR SET ####
######################################################

num_detectors = 1000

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

# used within the Minkowski distance calculation
# p = 3

# initialise parameters

counterT1 = 0
c0 = 0.85 # expected coverage rate for detectors
c1 = 0.999 # expected coverage rate training set
endFlag = False

hypercubeCentres = []

##################################################################################################
cube = 2**n
n_bins = 1

pts = list(range(0,cube,n_bins)) + [cube]
pairs = list(zip(pts[:-1],pts[1:]))


for p1 in product( *([pairs]*n) ):
    subcube = []
    divVal = 0
    for p2 in product(*p1):
        p22 = list(p2)
        divVal = [x / (2**n) for x in p22]
        subcube.append(divVal)

    centroid = np.mean(subcube, axis=0)
    hypercubeCentres.append(centroid)

# code adapted from https://stackoverflow.com/questions/72970441/finding-the-coordinates-of-cubes-or-hypercubes-in-n-dimensional-space-using-nump
##################################################################################################

# calculate the minimum distance from the centre of a hypercube to self
# also experimented with calculating the second and third minimum distances to self
# due to adaptations to the code calculating the second and third minimum distances will no longer work as expected and the commented code below
# has only been included to show proof of my workings

minDistances = []
newHCC = []
# secMinDistances = []
# secMin = []
# thirdMinDistances = []
# thirdMin = []
for centroid in hypercubeCentres:
    # low = math.inf
    # secondLow = math.inf
    # # thirdLow = math.inf
    # for s in Self:
    #     distHCCS = np.linalg.norm(centroid-s)

    #     if distHCCS < low:
    #         low = distHCCS
        
    #     if distHCCS > low and distHCCS < secondLow:
    #         secondLow = distHCCS
    #         secLowS = s
        
    #     # if distHCCS > secondLow and distHCCS < thirdLow:
    #     #     thirdLow = distHCCS
    #     #     thirdLowS = s
    
    # if low > 0.07:
    #     minDistances.append(low)
    #     secMinDistances.append(secondLow)
    #     secMin.append(secLowS)
    #     # thirdMinDistances.append(thirdLow)
    #     # thirdMin.append(thirdLowS)
    #     newHCC.append(centroid)

    distances = np.linalg.norm(Self - centroid, axis=1)

    # experimented with using Minkowski distance rather than Euclidean 
    # distances = np.sum(np.abs(Self - centroid)**p, axis=1)**(1/p) 
    low, secondLow = np.partition(distances, 1)[:2]
    
    if low > 0.07:
        minDistances.append(low)
        # secMinDistances.append(secondLow)
        # secMin.append(Self[np.argmin(distances)])
        newHCC.append(centroid)


hypercubeCentres = newHCC

for x in hypercubeCentres[::-1]:
    # Compute distances in bulk for detectors

    # experimented with checking for if the detectors are too close to each other
    # counterT0 = 0
    # if detectors:
    #     detector_coords = np.array([d[:n] for d in detectors])
    #     distances = np.linalg.norm(detector_coords - x, axis=1)
    #     if np.any(distances <= np.array([d[n] for d in detectors])):
    #         counterT0 += 1
    #         if counterT0 >= (1 / (1 - c0)):
    #             endFlag = True
    #             break
    #         continue
    
    # Compute radius
    distances_to_self = np.linalg.norm(Self - x, axis=1)
    # experimented with using Minkowski distance rather than Euclidean
    # distances_to_self = np.sum(np.abs(Self - x)**p, axis=1)**(1/p)

    r = np.min(distances_to_self - threshold)
    if r > threshold:
        xr = np.append(x, [r])
        detectors.append(xr)


# main loop
while (len(detectors) < num_detectors):

    counterT0 = 0
    phase1Flag = False

    while phase1Flag == False:
        # generate random detector
        x = np.random.rand(1,n)
        
        # set infinite radius
        r = math.inf
        phase1Flag = True

        for d in detectors:
            dPoints = d[0:n]
            distXD = np.linalg.norm(x-dPoints)
            # experimented with using Minkowski distance rather than Euclidean
            # distXD = np.sum(np.abs(x - dPoints)**p, axis=1)**(1/p)

            if distXD <= d[n]:
                # new detector centre is within radius of another detector
                counterT0 += 1
                if counterT0 >= (1 / (1-c0)):
                    #OUTPUT DETECTORS, END
                    endFlag = True
                    break

                phase1Flag = False
                break
        
        if endFlag:
            break

    if endFlag:
        break

    distances_to_self = np.linalg.norm(Self - x, axis=1)
    # experimented with using Minkowski distance rather than Euclidean
    # distances_to_self = np.sum(np.abs(Self - x)**p, axis=1)**(1/p)
    r = np.min(distances_to_self - threshold)    
    
    # check if radius is greater than the chosen threshold
    if r > threshold:        
        xr = np.append(x, [r])        
        detectors.append(xr)

        # the commented code below was used to add detectors that were near the hypercube centres taking ideas from Apollonian Gaskets and Fractals
        # However due to it not improving performance and other sections of the code being changed the below section will no longer work as expected 
        # And is only included to show how I attempted to implement it
        
        # if len(secMinDistances) > 0:
        #     apolloR = (secMinDistances[-1] - r) / 2
            
        #     apolloCentre = secMin[-1] + apolloR
            
        #     apolloCR = np.append(apolloCentre, [abs(apolloR)])
        #     detectors.append(apolloCR)
        #     secMinDistances = secMinDistances[:-1]
        
        # if len(thirdMinDistances) > 0:
        #     apolloR = (thirdMinDistances[-1] - r) / 2
            
        #     apolloCentre = thirdMin[-1] + apolloR
            
        #     apolloCR = np.append(apolloCentre, [abs(apolloR)])
        #     detectors.append(apolloCR)
        #     thirdMinDistances = thirdMinDistances[:-1]
    else:
        counterT1 +=1
    
    
    if counterT1 >= (1 / (1 - c1)):
        break

    # check for time constraint 
    midTime = time.time() - start_time
    if midTime > 12:
        break

    

# the below commented out code was implemented as an attempt to try and reduce the number of 'useless' detectors created however it didn't improve performance 
# and so wasn't included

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















    
