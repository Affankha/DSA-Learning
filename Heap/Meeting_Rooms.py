 # Heap -> Meeting Rooms

import heapq

def minMeetingRooms(meetings):
  meetings.sort();
  heap=[]

  for start, end in meetings:

    #if rooms are empty

    if heap and heap[0] <=start:
      heapq.heappop(heap)

    # add current meeting end time              

    heapq.heappush(heap, end)

  return len(heap)


meetings= [[9,10],[9,12],[11,13],[12,14]]

Result =minMeetingRooms(meetings)
print("Minimum meeting rooms are required is: ", Result)

