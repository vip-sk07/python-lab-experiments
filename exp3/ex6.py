flight_det=[("1012","6:00","12:00"),("1013","9:00","10:00"),("1014","8:00","11:00"),("1015","4:00","9:00")]
def dep_time(flight):
    return flight[1]
sorted_dep=sorted(flight_det,key=dep_time)
early=sorted_dep[0]
print("Departure times in sorted order:")
for i in range(len(sorted_dep)):
  print(f"Flight {i+1} ({sorted_dep[i][0]}) departs at {sorted_dep[i][1]} and arrives at {sorted_dep[i][2]}")
print(f"\nThe earliest departing flight is Flight {early[0]} which departs at {early[1]}")
