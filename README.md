Stock Portfolio Tracker (Python)
This is a simple, command-line-based stock portfolio tracker built with Python. It allows users to define their stock holdings, calculates the total investment value based on hardcoded prices, and provides a visual representation of the portfolio's distribution.

Features
Customizable Stock Prices: Easily update stock prices within the stock_prices dictionary.
Interactive Portfolio Input: Users can input stock symbols and quantities for their portfolio.
Investment Calculation: Automatically calculates the total value of the portfolio and individual stock investments.


Data Persistence: Saves a summary of the portfolio and investment details to a .txt file.
Visual Distribution: Generates a pie chart to illustrate the percentage distribution of investments across different stocks.
Technologies Used

Python: The core programming language.

matplotlib: For generating the pie chart visualization.

Dictionaries: Used for efficient storage and retrieval of stock prices and portfolio data.

Basic File I/O: For saving portfolio summaries.
How to Use
Clone the repository:
git clone <repository-url>
cd stock-portfolio-tracker
Run the Jupyter Notebook (or Python script): Execute the cells in the provided Jupyter Notebook (stock_portfolio_tracker.ipynb or similar).
Define Stock Prices: Modify the stock_prices dictionary in the first code cell to set the current prices for the stocks you want to track.
Input Your Portfolio: Follow the prompts to enter your stock symbols and the quantity of shares you own for each.
View Results: The script will calculate and display your total investment value. A .txt file (stock_portfolio.txt) will be created with a detailed summary.
Visualize: A pie chart will be displayed showing the distribution of your investments.
