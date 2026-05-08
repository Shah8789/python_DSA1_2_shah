speed = 20  # bottles per hour
setup_time = 0.5  # hours

orders = [ ("Red", 100),("Blue", 60),("Red", 80),("Green", 50)]

def calculate_time(sequence):
    total_time = 0
    prev_color = None
    switches = 0

    for color, qty in sequence:
        total_time += qty / speed
        if prev_color and prev_color != color:
            switches += 1
        prev_color = color

    total_time += switches * setup_time
    return total_time

# As per the given problem
original_time = calculate_time(orders)

# Optimized
optimized_orders = [("Red", 180),("Blue", 60),("Green", 50)]
optimized_time = calculate_time(optimized_orders)
print("Original:", original_time)
print("Optimized:", optimized_time)

