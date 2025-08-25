import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# Sample transaction data (replace with your actual data)
data = {
    'TransactionID': [1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 5, 5, 5],
    'Item': ['Artisan Bread', 'Fig Jam', 'Olive Oil', 'Gourmet Cheese', 'Espresso Beans', 
             'Artisan Bread', 'Balsamic Vinegar', 'Truffle Oil', 'Gourmet Cheese', 'Pasta', 'Wine',
             'Fig Jam', 'Olive Oil', 'Wine']
}
df = pd.DataFrame(data)

# Create a one-hot encoded transaction matrix
transactions = df.groupby('TransactionID')['Item'].apply(list).reset_index()
encoded_transactions = pd.get_dummies(transactions['Item'].apply(pd.Series).stack()).sum(level=0)

# Apply Apriori algorithm to find frequent itemsets
frequent_itemsets = apriori(encoded_transactions, min_support=0.2, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)

# Print the association rules (sorted by lift)
print("Association Rules:\n", rules.sort_values(by=['lift'], ascending=False))

#Further analysis can be done here, such as visualizing the rules or focusing on specific items.  
#For example, to visualize the rules based on confidence:
#import matplotlib.pyplot as plt
#plt.scatter(rules['confidence'], rules['lift'], alpha=0.5)
#plt.xlabel('Confidence')
#plt.ylabel('Lift')
#plt.title('Confidence vs Lift')
#plt.show()