# Data Science Specialization

A comprehensive repository containing Jupyter notebooks, tutorials, and practical examples covering the fundamentals of data science, machine learning, and related technologies.

## 📋 Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Topics Covered](#topics-covered)
- [Usage](#usage)
- [Dependencies](#dependencies)
- [Contributing](#contributing)
- [License](#license)

## 📖 Overview

This project serves as a complete learning path for data science, starting from basic Python programming concepts and progressing through advanced machine learning algorithms. Each module contains hands-on Jupyter notebooks with practical examples and exercises.

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Jupyter Notebook or VS Code with Jupyter extension
- Git

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Data_Science_Specialization
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   conda create -p venv python==3.9
   conda activate venv/
   ```
   Or using venv:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```
   Or open the notebooks directly in VS Code.

## 📁 Project Structure

```
Data_Science_Specialization/
│
├── 0_Functions/                    # Python functions basics
│   ├── filter_function.ipynb
│   ├── funtions.ipynb
│   ├── lambda_function.ipynb
│   └── map_function.ipynb
│
├── 1_File_handling/               # File I/O operations
│   ├── exception_handling.ipynb
│   ├── paths_os.ipynb
│   ├── read_write.ipynb
│   └── example.txt
│
├── 2_OOP/                         # Object-oriented programming
│   └── classes_and_obj.ipynb
│
├── 3_Numpy/                       # NumPy fundamentals
│   └── numpy_basics.ipynb
│
├── 4_Pandas/                      # Data manipulation with Pandas
│   ├── pandas_analysis.ipynb
│   └── world_population.csv
│
├── 5_Data_visualization/          # Data visualization techniques
│   ├── 0_matplotlib.ipynb
│   ├── matplotlib.ipynb
│   ├── batter.csv
│   └── sharma-kohli.csv
│
├── 6_Feature_Engineering/         # Feature engineering techniques
│   ├── 0_handling_missing_values.ipynb
│   ├── 1_imblanced_dataset.ipynb
│   ├── 2_imbalanced_SMOT.ipynb
│   ├── 3_outliers_with_5sum.ipynb
│   ├── 4_OneHotEncoding.ipynb
│   ├── 5_label_and_ordinalEncoding.ipynb
│   └── 6_target_guided_OrdEncoding.ipynb
│
├── 7_supervised_learning_algos/   # Supervised learning algorithms
│   ├── 1_Regression_machine_learning/
│   ├── 2_classification/
│   ├── 3_Decision_trees/
│   └── 4_Random_Forest/
│
├── 8_unspervised_learning_Algos/  # Unsupervised learning algorithms
│
├── data_gathering_sources/        # Data collection methods
│   ├── 1_different_files.ipynb
│   └── iris.json
│
├── EDA/                           # Exploratory Data Analysis
│   ├── EDA_ON_TITANICSET.ipynb
│   └── train.csv
│
├── framework/                     # Web application framework
│   ├── app.py
│   ├── jinja.py
│   └── templates/
│
├── basic_commands.txt             # Basic setup commands
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## 🎯 Topics Covered

### Programming Fundamentals
- Python functions (map, filter, lambda)
- File handling and exception management
- Object-oriented programming concepts

### Data Science Libraries
- **NumPy**: Array operations and mathematical computations
- **Pandas**: Data manipulation and analysis
- **Matplotlib/Seaborn**: Data visualization

### Machine Learning
- **Supervised Learning**:
  - Regression (Linear, Polynomial)
  - Classification (Logistic Regression)
  - Decision Trees and Random Forest
- **Unsupervised Learning**: Clustering algorithms

### Advanced Topics
- Feature Engineering (missing values, encoding, outliers)
- Exploratory Data Analysis (EDA)
- Data gathering from multiple sources

### Web Development
- Flask web applications
- Template rendering with Jinja2

## 💻 Usage

1. Navigate to any module directory
2. Open the relevant `.ipynb` notebook
3. Run the cells sequentially to follow the tutorial
4. Experiment with the code and modify examples

Each notebook contains:
- Theoretical explanations
- Code examples
- Practical exercises
- Visual outputs

## 📦 Dependencies

The project requires the following Python packages:

- `ipykernel` - Jupyter kernel for Python
- `matplotlib` - Plotting and visualization
- `pandas` - Data manipulation and analysis
- `seaborn` - Statistical data visualization
- `numpy` - Numerical computing
- `scikit-learn` - Machine learning algorithms
- `flask` - Web framework
- `streamlit` - Interactive web apps
- `plotly` - Interactive visualizations

## 🤝 Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch
3. Add new tutorials or improve existing ones
4. Submit a pull request

### Guidelines
- Follow the existing code style
- Add comments and documentation
- Test notebooks before submitting
- Update README if adding new modules

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Happy Learning! 🚀**

For questions or suggestions, please open an issue in the repository.