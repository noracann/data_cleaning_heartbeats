**Heartbeat Data Cleaning \+ Visualization**

**Overview**  
This project explores a dataset of heartbeat sounds, performing data cleaning and visualization using Python. This specific dataset was found via Kaggle and was used as it pertains to my interests in health and sound/music, but this exercise and work can be applied to much more.  
The dataset contains recordings labeled by cycle number, sound (S1/S2), and recording location.

**Steps Completed**

- **Explored dataset**: checked shape, columns, missing values  
- **Cleaned data**:  
  - Removed duplicates  
  - Handled missing values  
  - Renamed columns for clarity (fname → filename, cycle → cycle\_type)  
- **Analyzed data**:  
  - Distribution of heartbeat cycles  
  - Distribution of sounds (S1 vs S2)  
  - Recording locations  
  - Cross-tab of sound type vs location  
- **Visualized results**:  
  - Bar chart of heartbeat cycle distribution  
  - Bar chart of heart sound labels  
  - Bar chart of recording locations  
  - Stacked bar chart of sounds by location

**Tools \+ Skills**

- Python (Pandas, Matplotlib)  
- Data cleaning: handling duplicates, missing data, renaming columns  
- Exploratory Data Analysis (EDA)  
- Data visualization

**Outputs**

- Cleaned dataset: set\_a\_timing\_clean.csv  
- Charts:  
  - heartbeat\_cycles.png  
  - heart\_sounds.png  
  - locations.png   
  - Sound\_by\_location.png

**Future Improvements**

- Normalize location values (currently many unique numbers)  
- Build small dashboard (using Jupyter or Streamlit)  
- Extend analysis to multiple heartbeat datasets

