class vehicle:
    def __init__(self, seating_cost, no_of_seats, no_of_standing, no_of_wheelchair_users):
        self.seating_cost = seating_cost
        self.no_of_seats = no_of_seats
        self.no_of_standing = no_of_standing
        self.no_of_wheelchair_users = no_of_wheelchair_users

    def exit(self):
        print("The number of people that can sit are", self.no_of_seats)
        print("The cost of that is", self.seating_cost)
        print("The number of people that can stand are", self.no_of_standing)
        print("The number of wheelchairs that can be accommodated are", self.no_of_wheelchair_users)


class bus(vehicle):
    def __init__(self, seating_cost, no_of_seats, no_of_standing, no_of_wheelchair_users, bus_fare):
        super().__init__(seating_cost, no_of_seats, no_of_standing, no_of_wheelchair_users)
        self.bus_fare = bus_fare


o = bus(2, 26, 13, 2, 5)
o.exit()


        