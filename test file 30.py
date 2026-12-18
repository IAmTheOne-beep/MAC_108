#Train has two tracks leading to one platform. Train arrives at integer minutes,
#each takes clean_min minutes at the platform before departing. Write
#min_delays(arrivals, clean_min) where arrivals is a list of (arrival_time, track) pairs sorted
#by arrival_time. Return the total delay minutes across all trains if each train must wait until
#the platform is ree and any earlier train on the same track has left.

#First, make a list of arrival times for each track. I want to make a while loop that adds 10 entries,
#spaced out by 60 minutes.

a = 1
atrack_arrivals = {}
while a < 10:
    atrack_arrivals.update({a:a*100+700})
    a = a + 1
print(atrack_arrivals)

b = 1
btrack_arrivals = {}
while b < 20:
    btrack_arrivals.update({b:b*45+630})
    b = b + 1
print(btrack_arrivals)