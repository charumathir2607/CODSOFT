import pandas as pd
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("C:/Users/mcr24/OneDrive/Documents/CODSOFT/Task4_Recommendation_System/dataset/tmdb_5000_movies.csv")
credits = pd.read_csv("C:/Users/mcr24/OneDrive/Documents/CODSOFT/Task4_Recommendation_System/dataset/tmdb_5000_credits.csv")

movies = movies.merge(credits, on="title")

movies = movies[['movie_id', 'title', 'overview',
                 'genres', 'keywords', 'cast', 'crew']]

movies.dropna(inplace=True)


def convert(text):
    result = []
    for item in ast.literal_eval(text):
        result.append(item['name'])
    return result


def fetch_director(text):
    result = []
    for item in ast.literal_eval(text):
        if item['job'] == 'Director':
            result.append(item['name'])
    return result

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
movies['cast'] = movies['cast'].apply(convert)
movies['crew'] = movies['crew'].apply(fetch_director)

movies['overview'] = movies['overview'].apply(lambda x: x.split())

for column in ['genres', 'keywords', 'cast', 'crew']:
    movies[column] = movies[column].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

movies['tags'] = (
    movies['overview'] +
    movies['genres'] +
    movies['keywords'] +
    movies['cast'] +
    movies['crew']
)

new_df = movies[['movie_id', 'title', 'tags']].copy()

new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x))
new_df['tags'] = new_df['tags'].str.lower()

cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()

similarity = cosine_similarity(vectors)

def recommend(movie):
    movie = movie.lower()

    matches = new_df[new_df['title'].str.lower() == movie]

    if matches.empty:
        print("Movie not found.")
        return

    movie_index = matches.index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    print(f"\nRecommended movies for '{matches.iloc[0]['title']}':\n")

    for item in movies_list:
        print(new_df.iloc[item[0]].title)


while True:
    movie_name = input("\nEnter a movie name (or type 'exit' to quit): ")

    if movie_name.lower() == "exit":
        print("Goodbye!")
        break

    recommend(movie_name)