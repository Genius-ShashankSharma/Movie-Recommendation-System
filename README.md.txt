🎬 Movie Recommender System

A machine learning-based movie recommendation web application that suggests similar movies based on the movie selected by the user. The project is built using Python, data science libraries, and an interactive web interface.

🚀 Live Web App

You can run the web app using this link:

http://localhost:8501/

After opening the link:

Select a movie from the dropdown
Click Recommend
The app will show 5 similar movies along with their posters
📌 Features
Select any movie from the dataset
Get top 5 similar movie recommendations
Movie posters are fetched using the TMDB API
Interactive UI built using Streamlit
Fast recommendation using cosine similarity
Simple and clean design
🧠 How the Project Works

This project uses content-based recommendation. It recommends movies based on similarity between movie features.

The main steps used in the project:

1. Data Collection

Movie dataset containing title, genres, cast, keywords, and overview

2. Data Preprocessing

Important features are combined into one column
Text cleaning is applied

3. Feature Extraction

CountVectorizer is used to convert text data into numerical vectors

4. Similarity Calculation

Cosine similarity is used to find similar movies

5. Web Application

The model is connected to a web interface using Streamlit
🛠️ Technologies Used
Python
Pandas
NumPy
Scikit-learn
Streamlit
TMDB API
📂 Project Structure
movie-recommender-system/
│
├── app.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
└── README.md
⚙️ How to Run This Project
Step 1 – Clone the repository
git clone https://github.com/your-username/movie-recommender-system.git
Step 2 – Install required libraries
pip install -r requirements.txt
Step 3 – Run the application
streamlit run app.py

After running the above command, open this link in your browser:

http://localhost:8501/
🎯 Future Improvements
Add movie ratings and release year
Improve UI using advanced Streamlit components
Add search feature with auto-suggestion
Improve recommendation accuracy using advanced ML models
👨‍💻 Author

Developed as a machine learning project to understand how recommendation systems work and how to deploy them using Streamlit.