import matplotlib.pyplot as plt

def plot_sales(df):
    df.groupby('Region')['Sales'].sum().plot(kind='bar')
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.show()