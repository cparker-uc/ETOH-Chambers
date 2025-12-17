import os
from numpy import loadtxt

#initial directory
dir0 = "/home/timmelab/ETOH/bash_script"

#number of line in tail ~10min
NL=600;

#Create temp file

####
# awk {'print $3'} prints the 3rd column of the file, which is the microphone sound data
# so these 2 lines just take the noise level data and put it in a temporary file
####
fname="tail -n " + str(NL) + " " + dir0 + "/ETOH_microphone_temp_humid_vapor_data.txt|awk {'print $3'}" 
os.system(fname + ">> " + dir0 + "/tmp_pow.txt")

#read text file into NumPy array
data = loadtxt(dir0 + '/tmp_pow.txt')

sum_data = sum(data)
print(sum_data)

####
# If we have less than 10,000 total (total what? not sure, is it dB?) in the column from the last 24 hours, it emails
# This runs much more than once per 24 hours, I think, so why are we averaging over the entire day?
# Probably should just sum the last 5 minutes and see if that's reasonable
# I'll leave it as it is for the moment, though, until we can test this with the actual system
####
if sum_data<=10000:
        #Run email script
        os.system(dir0 + "/ETOH_microphone_down_email_send.txt")
  
#delete tmp file
os.system("rm " + dir0 + "/tmp_pow.txt")
