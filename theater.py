# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#   Level 1: Scans each row from left to right and collects every "O". Rows and seats are numbered so use range + 1 or enumerate with start=1 to give the numers the ticket counter uses directly
#   Level 2: For every row, go through it with a window of 'size' seats across it, starting at every position that still fits. if every seat in the window is open, build list of pairs for that window and add it to the results.
#   Level 3: Check every valid window the same way. Skip any window that has a  taken seat or a taken seat right next to it (wall is space.) Score each window by how far its middle is from the middle of the theater. Keep lowest score. Ties broken by row further from screen then seat further left
from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []
    for row_num, row in enumerate(chart, start=1):
        for seat_num, seat in enumerate(row, start=1):
            if seat == "O":
                seats.append((row_num, seat_num))

    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []
    for row_num, row in enumerate(chart, start=1):
        for start in range(len(row)-size+1):
            block = row[start:start + size]
            if all(seat == "O" for seat in block):
                spot = []
                for i in range(size):
                    seat_num = start +i +1
                    spot.append((row_num, seat_num))
                spots.append(spot)
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    mid_row = (len(chart)+1)/2
    best = None
    best_key=None
    for row_num, row in enumerate(chart, start=1):
        mid_seat = (len(row)+1)/2
        for start in range(len(row)-size+1):
            #The group has to fit: every seat in window is open
            if not all(seat == "O" for seat in row[start:start+size]):
                continue
            #Seat on each side has to open or the wall
            left_ok = start==0 or row[start -1]=="O"
            right_ok = start+size==len(row) or row[start+size]=="O"
            if not (left_ok and right_ok):
                continue
            #Distance from middle of theater
            group_mid = start + (size+1)/2
            distance = abs(row_num-mid_row)+abs(group_mid-mid_seat)

            #Lower is better. Ties: further from screen (bigger row) then further left (smaller start)
            key = (distance, -row_num, start)
            if best_key is None or key < best_key:
                best_key=key
                best=(row_num, start+1)
    return best


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    #print(open_seats(CHART))
    #print(all_spots(CHART, 2))
    print(best_spot(CHART, 2))
