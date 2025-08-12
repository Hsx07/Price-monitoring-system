Project Requirements and Installation Instructions

I developed a real-time product price monitoring system using Flask, 
Python, and several other libraries. The system allows users to select products, 
view real-time price monitoring, and interact with data visualizations, such as graphs. 
The following document describes the setup, libraries used, and how I successfully built and 
deployed the web-based system.

I developed a real-time product price monitoring system using Flask and Python. 
After setting up the environment and installing necessary libraries such as Flask, 
Pandas, Matplotlib, and Scikit-learn, I created a simple web application that allows 
users to log in using a complex password. Users can select a product 
from a dropdown list, and the application simulates real-time price monitoring. 
The system calculates and visualizes price trends using machine learning models and graphs. 
By running the Flask app, I accessed the web interface through a browser by navigating to 
the Flask server's address (usually http://127.0.0.1:5000), where I could interact with the 
product selection, view monitoring results, and see the corresponding graphical analysis.



Libraries Used and Installation
To build this project, I used the following libraries and tools:

Python 3.8+

I used Python 3.8 for this project as it is compatible with all the libraries used.

To check if Python was installed, I ran:

python --version
PyCharm IDE

I developed the project using PyCharm. I set up the project within PyCharm to write, test, and run the Python code seamlessly.

Flask

I used Flask to create a simple and lightweight web server for this project. Flask is a micro-framework for Python that allows for easy creation of web applications.

To install Flask, I used the following command:

pip install flask
Other Libraries and Tools

Here are the additional libraries I installed to handle data processing, visualization, and machine learning:

pip install pandas numpy matplotlib seaborn scikit-learn
These libraries helped with:

Data Handling: Pandas for managing and analyzing data.

User Interface: Tkinter for creating the GUI to display model results.


Steps to Set Up and Run the Project
Project Setup:

After installing the necessary libraries, I created the folder structure and placed the data files (config.csv, price_history.csv, products.csv, tracking.csv) in the /data folder.

I then created the main Python file (app.py) and included the Flask web server code to handle the product selection, price monitoring, and graphing.

Data Handling:

I used Pandas to read the CSV files and merged them as needed. I cleaned and preprocessed the data by handling missing values and normalizing the numeric columns.

I visualized the data using Seaborn and Matplotlib, showing graphs like histograms, boxplots, and correlation heatmaps to perform Exploratory Data Analysis (EDA).

I evaluated the models based on their performance metrics, such as Mean Squared Error (MSE) and R² score.

Progress Bar & Real-Time Price Monitoring:

I implemented a progress bar on the Flask web page, which filled up as the user interacted with the system. The progress bar visually represented the time taken for the price monitoring process.

Once the progress bar reached 100%, I displayed the real-time prices and a graph for the selected product.

GUI:

I used Tkinter to create a simple user interface that displays the evaluation results from the machine learning models, allowing users to see how well each model performed in predicting prices.

The user can view the Model Results, including MSE and R² scores, directly from the GUI.

How the Web System Works
Product Selection:

After logging in, the user is prompted to select a product from a dropdown. Upon submission, the progress bar begins to fill up, indicating that the system is processing the data.

Price Monitoring & Graphing:

Once the progress bar reaches 100%, the system fetches real-time price data for the selected product and displays the price monitoring list along with a graph showing the price trends from 2010 to 2025.

Machine Learning Models:

The system runs five machine learning models on the processed data, evaluates them, and displays the results in a GUI window using Tkinter.

Visualization:

The system uses Matplotlib to generate graphs, showing the predicted price trends based on the model outputs.

Key Points I Learned and Implemented
Data Preprocessing: Handling missing values, encoding categorical data, and scaling numerical features were crucial for preparing the data for machine learning models.

Model Evaluation: By using multiple models, I could compare their performance and select the best one for price prediction.

Visualization: Visualizing data and model results is an essential step to understand the patterns and make the predictions more interpretable.

User Interface: I learned how to use Tkinter to build a simple yet effective GUI to display model results and interact with the user.

Modeling Results

I began by preprocessing the data where I handled missing values by filling them with the mean for numerical columns and encoded categorical variables using one-hot encoding. I scaled the numerical columns using StandardScaler to normalize the data for better model performance. 
After preprocessing, I performed Exploratory Data Analysis (EDA), including 
generating histograms, box plots, and a correlation heatmap to understand the 
distribution of the data and identify any potential relationships between the features.

Final Thoughts
This project allowed me to work with Flask to create a web-based system that integrates data analysis, machine learning, and a GUI. It gave me hands-on experience in data preprocessing, model evaluation, and deploying a machine learning-based web application.

