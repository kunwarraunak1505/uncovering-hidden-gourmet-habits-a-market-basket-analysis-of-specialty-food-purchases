# Uncovering Hidden Gourmet Habits: A Market Basket Analysis of Specialty Food Purchases

**Overview:**

This project performs a market basket analysis on a dataset of specialty food purchases to uncover hidden product affinities.  The goal is to identify unexpected relationships between products, allowing for the development of more effective targeted marketing campaigns and optimized product placement strategies to increase revenue. This analysis leverages association rule mining techniques to reveal valuable insights into consumer purchasing behavior within the specialty food market.

**How to Run:**

1. **Clone the repository:**  `git clone <repository_url>`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the analysis:** `python main.py`

**Note:** Ensure you have a suitable Python environment (Python 3.7 or higher recommended) and the necessary packages installed before running the script.  The dataset used for the analysis should be placed in the specified location within the project directory (details can be found in `main.py` or a dedicated `data` folder).

**Example Output:**

The script will generate an output file (e.g., `output.csv` or a similar specified name within `main.py`) containing association rules.  Each rule will consist of:

* **Antecedent:** A set of products frequently purchased together.
* **Consequent:** A product frequently purchased *after* the antecedent.
* **Support:** The frequency of the combined antecedent and consequent.
* **Confidence:** The probability that the consequent will be purchased given the antecedent is purchased.
* **Lift:** A measure of how much more frequently the consequent is purchased when the antecedent is also purchased, compared to its overall purchase frequency.


This allows for easy identification of strong and unexpected relationships between products, informing targeted marketing and product placement strategies.  Further analysis and visualization of the output can be performed using tools such as pandas and matplotlib.