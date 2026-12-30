# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []
    for r in range(len(chart)):
        for c in range(len(chart[r])):
            if chart[r][c] == "O":
                seats.append((r+1, c+1))
    return seats



# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    seats = open_seats(chart)
    spots = []
    for i in range(len(seats) - size + 1):
        group = seats[i:i + size]
        if (group[-1][0] - group[0][0] == 0 
            and group[-1][1] - group[0][1] == size - 1):
                spots.append(group)
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    spots = all_spots(chart, size)
    best = None
    best_distance = len(chart[0]) + len(chart)
    best_r_distance = len(chart)
    if len(spots) == 0:
        return None
    for spot in spots:
        left = spot[0][1] == 1 or chart[spot[0][0] - 1][spot[0][1] - 2] == "O"
        right = spot[-1][1] == len(chart[0]) or chart[spot[-1][0] - 1][spot[-1][1]] == "O"
        median = (len(chart[0]) + 1)/2
        r_median = (len(chart) + 1)/2
        spot_median = (spot[0][1] + spot[-1][1])/2
        spot_r_median = (spot[0][0] + spot[-1][0])/2
        distance = abs(spot_median - median)
        r_distance = abs(spot_r_median - r_median)
        total_distance = distance + r_distance
        if left and right:
            if (total_distance < best_distance 
                or (total_distance == best_distance and r_distance < best_r_distance)
                or (total_distance == best_distance and r_distance == best_r_distance and spot[0][0] > best[0])):
                best_distance = total_distance
                best_r_distance = r_distance
                best = spot[0]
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
    print(open_seats(CHART))
