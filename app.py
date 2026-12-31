
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st


st.set_page_config(
    page_title="Tidepool Biodiversity Portfolio",
    page_icon="🌊",
    layout="wide"
)

# Custom CSS


st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #071E2E;
    color: #FFFFFF;
}

/* Headings */
h1, h2, h3, h4 {
    color: #48CAE4 !important;
}

/* General text */
.stApp p,
.stApp li,
.stApp label,
.stApp span {
    color: #FFFFFF;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0B3045;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Information boxes - Pipeline and Technologies */
[data-testid="stAlert"] {
    background-color: #16445B !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 10px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #FFFFFF !important;
    font-weight: 600;
}

/* Dataset metrics */
[data-testid="stMetric"] {
    background-color: #16445B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #48CAE4;
}

[data-testid="stMetric"] * {
    color: #FFFFFF !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    background-color: #16445B;
}

/* Buttons */
.stButton button {
    background-color: #0077B6;
    color: #FFFFFF !important;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

/* Input labels */
.stNumberInput label,
.stSelectbox label {
    color: #FFFFFF !important;
}

/* Fix text visibility inside information cards */
div[data-testid="stAlert"] * {
    color: #071E2E !important;
}

/* Make card text bold and readable */
div[data-testid="stAlert"] p {
    font-size: 16px !important;
    font-weight: 700 !important;
}

/* Keep card backgrounds light */
div[data-testid="stAlert"] {
    background-color: #EAF2FF !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)



# Sidebar
st.sidebar.title("🌊 Tidepool Project")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "About Project", "Dataset", "Exploratory Data Analysis",
     "Machine Learning", "Prediction"]
)

# Home page
if page == "Home":

    st.title("🌊 Tidepool Biodiversity Prediction")

    st.subheader(
        "Predicting Marine Species Richness Using Machine Learning"
    )

    st.write("---")

    st.markdown("""
    ### Welcome to My Project Portfolio!

    Exploring marine biodiversity through data science and
    machine learning.

    This project aims to predict the number of marine species
    present in tidepool ecosystems using environmental features.
    """)

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Dataset Records", "5,000")

    with col2:
        st.metric("Dataset Features", "28")

    with col3:
        st.metric("Target Variable", "Species Richness")

    st.write("---")

    st.subheader("Project Highlights")

    st.write("""
    - Data cleaning and preprocessing
    - Exploratory Data Analysis
    - Feature encoding
    - Machine Learning model development
    - Model evaluation and comparison
    - Species richness prediction
    """)

# Other pages

elif page == "About Project":

    st.title("About the Project")

    st.write("---")

    st.subheader("🌊 Project Overview")

    st.write("""
    Tidepool Biodiversity Prediction is a machine learning
    project that focuses on predicting marine species richness
    in tidepool ecosystems.

    Tidepools are small coastal habitats that support a variety
    of marine organisms. Their biodiversity can be influenced
    by environmental and geographical conditions.

    In this project, machine learning algorithms are used to
    understand these relationships and predict species richness.
    """)

    st.divider()

    st.subheader("🎯 Project Objective")

    st.write("""
    The main objective is to develop a machine learning model
    that can predict the number of species found in a tidepool
    based on the available environmental features.
    """)

    st.divider()

    st.subheader("⚙️ Project Workflow")

    st.markdown("""
    1. Data Collection
    2. Data Understanding
    3. Data Cleaning
    4. Exploratory Data Analysis
    5. Data Preprocessing
    6. Feature Encoding
    7. Model Building
    8. Model Evaluation
    9. Species Richness Prediction
    """)

    st.divider()

    st.subheader("🛠️ Technologies Used")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("Python")

    with col2:
        st.info("Pandas & NumPy")

    with col3:
        st.info("Scikit-learn")

    col4, col5 = st.columns(2)

    with col4:
        st.info("Matplotlib & Seaborn")

    with col5:
        st.info("Streamlit")
    

    
    st.divider()

    st.subheader("🔄 Project Pipeline")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📂 Data Collection")
        st.info("🧹 Data Cleaning")
        st.info("📊 EDA")

    with col2:
        st.info("⚙️ Preprocessing")
        st.info("🔠 Feature Encoding")
        st.info("🤖 Model Training")

    with col3:
        st.info("📈 Model Evaluation")
        st.info("🔮 Prediction")
        st.info("🌊 Biodiversity Insights")



elif page == "Dataset":

    st.title("📊 Dataset Overview")

    st.write("---")

    st.subheader("About the Dataset")

    st.write("""
    The dataset contains information about tidepool ecosystems
    and their environmental characteristics.

    It contains 5,000 records and 28 columns.
    The target variable is species_richness.
    """)

    st.divider()

    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", "5,000")

    with col2:
        st.metric("Total Columns", "28")

    with col3:
        st.metric("Target Variable", "species_richness")

    st.divider()

    st.subheader("Feature Categories")

    st.markdown("""
    **Numerical Features**
    - Environmental measurements
    - Numerical tidepool characteristics

    **Categorical Features**
    - Site
    - Rock Type

    **Target Variable**
    - Species Richness
    """)

    st.divider()

    st.subheader("Data Preprocessing")

    st.write("""
    The following preprocessing steps were performed:

    1. Checked for missing values.
    2. Checked for duplicate records.
    3. Removed the pool_id column.
    4. Separated input features and target variable.
    5. Applied One-Hot Encoding to categorical features.
    6. Split the dataset into training and testing sets.
    """)

    st.info("""
    Training records: 4,000

    Testing records: 1,000

    Encoded features: 39
    """)



elif page == "Exploratory Data Analysis":

    st.title("📈 Exploratory Data Analysis")

    st.write("---")

    st.subheader("Upload Tidepool Dataset")

    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        st.success("Dataset uploaded successfully!")

        st.subheader("Dataset Preview")

        st.dataframe(df.head())

        st.write("Dataset Shape:", df.shape)

        st.divider()

        st.subheader("Species Richness Distribution")

        fig, ax = plt.subplots()

        sns.histplot(
            df["species_richness"],
            kde=True,
            ax=ax
        )

        ax.set_title("Distribution of Species Richness")
        ax.set_xlabel("Species Richness")

        st.pyplot(fig)

        st.divider()

        st.subheader("Correlation Heatmap")

        numeric_df = df.select_dtypes(include="number")

        fig, ax = plt.subplots(figsize=(10, 6))

        sns.heatmap(
            numeric_df.corr(),
            annot=True,
            cmap="coolwarm",
            ax=ax
        )

        st.pyplot(fig)

    else:
        st.info("Please upload your Tidepool CSV dataset to view the analysis.")



elif page == "Machine Learning":

    st.title("🤖 Machine Learning Models")

    st.write("---")

    st.subheader("Model Development")

    st.write("""
    Different machine learning algorithms were trained to
    predict species richness.

    The models were evaluated using regression metrics.
    """)

    st.divider()

    st.subheader("Algorithms Used")

    models = [
        "Linear Regression",
        "Decision Tree Regressor",
        "Random Forest Regressor",
        "K-Nearest Neighbors (KNN)",
        "Support Vector Regression (SVR)"
    ]

    for model in models:
        st.write("🔹", model)

    st.divider()

    st.subheader("Model Performance Comparison")

    results = pd.DataFrame({
        "Model": [
            "Linear Regression",
            "Decision Tree",
            "Random Forest",
            "KNN",
            "SVR"
        ],

        "R2 Score": [
            0.4918,
            -0.1196,
            0.4951,
            0.2249,
            0.464
        ],

        "RMSE": [
            7.387,
            None,
            None,
            None,
            None
        ]
    })

    st.dataframe(results, use_container_width=True)

    st.divider()

    st.subheader("R² Score Comparison")

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
        data=results,
        x="Model",
        y="R2 Score",
        ax=ax
    )

    ax.set_title("Model R² Score Comparison")
    ax.set_xlabel("Machine Learning Models")
    ax.set_ylabel("R² Score")

    plt.xticks(rotation=25)

    st.pyplot(fig)

    st.divider()

    st.subheader("Model Evaluation Metrics")

    st.markdown("""
    **R² Score:** Measures how well the model explains
    variation in the target variable.

    **MAE:** Mean Absolute Error.

    **MSE:** Mean Squared Error.

    **RMSE:** Root Mean Squared Error.
    """)

    st.success("""
    Based on the initial results, Random Forest achieved
    the highest R² score among the five models.
    """)



elif page == "Prediction":

    import pickle

    st.title("🔮 Species Richness Prediction")

    st.write("""
    Enter the environmental conditions below
    to predict the species richness of a tidepool.
    """)

    # Load saved files
    with open("tidepool_model.sav", "rb") as file:
        model = pickle.load(file)

    with open("tidepool_preprocessing.sav", "rb") as file:
        preprocessing = pickle.load(file)

    with open("tidepool_categories.sav", "rb") as file:
        categories = pickle.load(file)

    st.subheader("Enter Environmental Details")

    input_data = {}

    # Numerical inputs
    for column in preprocessing["numeric_columns"]:

        input_data[column] = st.number_input(
            column,
            value=float(
                preprocessing["numeric_fill_values"][column]
            )
        )

    # Categorical inputs
    for column in preprocessing["categorical_columns"]:

        input_data[column] = st.selectbox(
            column,
            categories[column]
        )

    if st.button("Predict Species Richness"):

        input_df = pd.DataFrame([input_data])

        # One-Hot Encoding
        input_df = pd.get_dummies(
            input_df,
            columns=preprocessing["categorical_columns"],
            drop_first=True,
            dtype=int
        )

        # Match training columns
        input_df = input_df.reindex(
            columns=preprocessing["encoded_columns"],
            fill_value=0
        )

        # Prediction
        prediction = model.predict(input_df)

        st.success(
            f"Predicted Species Richness: {prediction[0]:.2f}"
        )



# Footer
st.divider()

st.markdown("""
<div style="text-align:center; padding:20px;">

<h3 style="color:#48CAE4;">🌊 Tidepool Biodiversity Prediction</h3>

<p>Developed by <b>Karthika M Suresh</b></p>

<p>Data Science | Machine Learning | Python</p>

<p>Built using Streamlit</p>

</div>
""", unsafe_allow_html=True)
