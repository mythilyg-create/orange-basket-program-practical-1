
class Orange:

    # Constructor
    def __init__(self, color, weight):
        self.color = color
        self.weight = weight

    # Display orange details
    def display(self):
        # TODO: Display color and weight
        pass


class Basket:

    # Constructor
    def __init__(self):
        self.oranges = []

    # Add orange to basket
    def add_orange(self, orange):
        # TODO: Add orange to the list
        pass

    # Display basket contents
    def display_basket(self):
        # TODO: Display all oranges
        pass

    # Calculate total weight
    def total_weight(self):
        # TODO: Calculate and display total weight
        pass


# Create Orange objects
orange1 = Orange("Red", 150)
orange2 = Orange("Green", 120)
orange3 = Orange("Orange", 180)

# Create Basket object
basket = Basket()

# Add oranges
basket.add_orange(orange1)
basket.add_orange(orange2)
basket.add_orange(orange3)

# Display basket
basket.display_basket()

# Calculate total weight
basket.total_weight()
