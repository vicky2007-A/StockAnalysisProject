# Data-Driven Stock Analysis: Organizing, Cleaning, and Visualizing Market Trends

# Project Overview

This project analyzes Nifty 50 stock market data using Python, MySQL, and data visualization techniques. The objective is to organize, clean, analyze, and visualize stock performance trends for investors and analysts.

# Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn
* MySQL
* SQLAlchemy
* YAML
* CSV

# Dataset

The dataset contains daily stock information for Nifty 50 companies, including:

* Open Price
* Close Price
* High Price
* Low Price
* Volume
* Date

Data was originally provided in YAML format and converted into CSV files for analysis.

# Project Workflow

## 1. Data Extraction

* Extracted stock data from YAML files.
* Converted YAML files into stock-wise CSV files.

## 2. Data Cleaning

* Removed duplicate records.
* Removed null values.
* Converted date columns into proper datetime format.
* Sorted records by date.

## 3. Stock Performance Analysis

* Calculated yearly returns.
* Identified Top 10 Green Stocks.
* Identified Top 10 Red Stocks.

## 4. Market Summary

* Total Green Stocks
* Total Red Stocks
* Average Stock Price
* Average Trading Volume

## 5. Volatility Analysis

* Calculated daily returns.
* Calculated stock volatility using standard deviation.
* Generated Top 10 Most Volatile Stocks chart.

## 6. Cumulative Return Analysis

* Calculated cumulative returns.
* Identified Top 5 Performing Stocks.
* Generated cumulative return line chart.

## 7. Sector Analysis

* Merged stock data with sector information.
* Calculated average yearly return by sector.
* Generated sector performance chart.

## 8. Correlation Analysis

* Calculated stock price correlations.
* Generated correlation heatmap.

## 9. Database Integration

Database Name: stock_analysis

Table Name: stock_prices

Total Records Imported: 14,200

# Generated Outputs

* Volatility Chart
* Cumulative Return Chart
* Sector Performance Chart
* Correlation Heatmap

# Project Structure

StockAnalysisProject/

* data/
* csv_files/
* cleaned_data/
* python_scripts/
* volatility_chart.png
* cumulative_return_chart.png
* sector_performance_chart.png
* correlation_heatmap.png
* README.md

# Conclusion

This project successfully transformed raw stock market data into meaningful insights through data cleaning, analysis, visualization, and database integration. The generated dashboards and reports can help investors understand stock performance trends and make informed decisions.
