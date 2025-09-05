# Coffee Machine Simulation

A simple Python console program that simulates a coffee machine.

## Features
- Order drinks: **espresso**, **latte**, or **cappuccino**
- Machine checks resource availability before making a drink
- Processes coins (quarters, dimes, nickels, pennies) and calculates total in dollars
- Handles transactions: refunds money if not enough, accepts payment, and gives change
- Tracks **profit** over time
- Deducts resources after each successful order
- Special commands:
  - `report` → shows remaining resources and profit
  - `refill` → lets the user restock resources
  - `off` → turns off the machine

## Example Run

What would you like? (espresso/latte/cappuccino): latte
Please insert coins.
How many quarters? ($0.25): 10
How many dimes? ($0.10): 0
How many nickels? ($0.05): 0
How many pennies? ($0.01): 0
Here is $0.50 in change.
Here is your latte ☕. Enjoy!


## Installation & Usage
1. Clone the repo:
   ```bash
   git clone https://github.com/your-username/coffee-machine.git
   cd coffee-machine

2. Run the program:

   python main.py

## Tech

Python 3.x