import marimo

__generated_with = "0.8.0"
app = marimo.App()

@app.cell
def __():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    # User Email: 22f3000879@ds.study.iitm.ac.in
    return mo, np, plt

@app.cell
def __(mo):
    # Create an interactive slider to control the number of data points
    # This widget drives the rest of the notebook's logic
    points_slider = mo.ui.slider(
        start=10, 
        end=500, 
        step=10, 
        value=100, 
        label="Number of Data Points"
    )
    
    # Display the slider widget
    points_slider
    return points_slider,

@app.cell
def __(np, points_slider):
    # DEPENDENCY 1: This cell depends on the slider state
    # Data Flow: Widget -> Variable (N) -> Data Generation
    
    N = points_slider.value
    
    # Generate synthetic data based on slider value
    x = np.linspace(0, 10, N)
    noise = np.random.normal(0, 1.5, N)
    y = 2.5 * x + noise
    
    return N, noise, x, y

@app.cell
def __(N, mo):
    # DEPENDENCY 2: This cell depends on the extracted value N
    # Data Flow: Variable (N) -> Dynamic Markdown Output
    
    mo.md(
        f"""
        ### Real-time Data Summary
        
        Currently analyzing a dataset with **{N}** observation points.
        
        _Adjust the slider above to see this text update instantly._
        """
    )
    return

@app.cell
def __(mo, plt, x, y):
    # DEPENDENCY 3: This cell depends on the generated arrays x and y
    # Data Flow: Arrays -> Visualization
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(x, y, alpha=0.6, c='blue', edgecolors='w')
    ax.set_title(f"Variable Relationship Analysis")
    ax.set_xlabel("Independent Variable (X)")
    ax.set_ylabel("Dependent Variable (Y)")
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # Display the plot using Marimo's HTML wrapper
    mo.as_html(fig)
    return ax, fig

if __name__ == "__main__":
    app.run()
