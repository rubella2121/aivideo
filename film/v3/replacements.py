from episode import *
# Full segments are independently replaceable with no timing drift
for a,b in [(1657,1674)]:
 delivery='v3/reels/fix%d.mp4'%a
 deliver(a,b,delivery)
