
import os

# Movie Recommendation System based on user preferences

movies = [
    {"title": "Inception", "genres": ["sci-fi", "thriller", "action"], "rating": 8.8},
    {"title": "The Dark Knight", "genres": ["action", "thriller", "crime"], "rating": 9.0},
    {"title": "Interstellar", "genres": ["sci-fi", "drama", "adventure"], "rating": 8.6},
    {"title": "The Godfather", "genres": ["crime", "drama"], "rating": 9.2},
    {"title": "Forrest Gump", "genres": ["drama", "romance", "comedy"], "rating": 8.8},
    {"title": "The Matrix", "genres": ["sci-fi", "action"], "rating": 8.7},
    {"title": "Pulp Fiction", "genres": ["crime", "thriller", "drama"], "rating": 8.9},
    {"title": "The Shawshank Redemption", "genres": ["drama", "crime"], "rating": 9.3},
    {"title": "Avengers: Endgame", "genres": ["action", "adventure", "sci-fi"], "rating": 8.4},
    {"title": "The Lion King", "genres": ["animation", "adventure", "drama"], "rating": 8.5},
    {"title": "Titanic", "genres": ["romance", "drama"], "rating": 7.9},
    {"title": "Toy Story", "genres": ["animation", "comedy", "adventure"], "rating": 8.3},
    {"title": "Joker", "genres": ["thriller", "crime", "drama"], "rating": 8.4},
    {"title": "Parasite", "genres": ["thriller", "drama", "comedy"], "rating": 8.5},
    {"title": "Spider-Man: No Way Home", "genres": ["action", "adventure", "sci-fi"], "rating": 8.3},
]

def get_user_preferences():
    available_genres = ["action", "sci-fi", "drama", "thriller", "romance", "comedy", "crime", "adventure", "animation"]
    
    print("\n   AI Movie Recommendation System  ")
    print("\nAvailable genres:")
    for i, genre in enumerate(available_genres, 1):
        print(f"  {i}. {genre}")
    
    print("\nEnter genre numbers separated by commas (e.g., 1,3,5):")
    while True:
        try:
            choices = input("Your choices: ").strip().split(",")
            selected_indices = [int(c.strip()) - 1 for c in choices]
            selected_genres = [available_genres[i] for i in selected_indices if 0 <= i < len(available_genres)]
            if selected_genres:
                break
            print("Invalid selection. Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Enter numbers separated by commas.")
    
    print("\nMinimum rating (1-10, press Enter to skip):")
    min_rating_input = input("Rating: ").strip()
    min_rating = float(min_rating_input) if min_rating_input else 0.0

    return selected_genres, min_rating

def calculate_similarity(movie_genres, user_genres):
    # Count how many user-preferred genres match the movie
    matches = len(set(movie_genres) & set(user_genres))
    return matches / len(user_genres) if user_genres else 0

def recommend_movies(user_genres, min_rating, top_n=5):
    scored_movies = []
    
    for movie in movies:
        if movie["rating"] < min_rating:
            continue
        
        similarity = calculate_similarity(movie["genres"], user_genres)
        if similarity > 0:
            # Combined score: 70% genre match + 30% normalized rating
            score = (similarity * 0.7) + ((movie["rating"] / 10) * 0.3)
            scored_movies.append({**movie, "score": round(score, 3), "match": similarity})
    
    # Sort by score descending
    scored_movies.sort(key=lambda x: x["score"], reverse=True)
    return scored_movies[:top_n]

def display_recommendations(recommendations, user_genres):
    if not recommendations:
        print("\nNo movies found matching your preferences. Try lowering the minimum rating.")
        return
    
    print(f"\n=== Top {len(recommendations)} Recommendations for genres: {', '.join(user_genres)} ===\n")
    for i, movie in enumerate(recommendations, 1):
        matched = set(movie["genres"]) & set(user_genres)
        print(f"{i}. {movie['title']}")
        print(f"   Genres   : {', '.join(movie['genres'])}")
        print(f"   Rating   : {movie['rating']}/10")
        print(f"   Matched  : {', '.join(matched)}")
        print(f"   Score    : {movie['score']}\n")

def main():
    user_genres, min_rating = get_user_preferences()
    print(f"\nFinding movies matching: {', '.join(user_genres)} with rating >= {min_rating or 'any'}...")
    
    recommendations = recommend_movies(user_genres, min_rating)
    display_recommendations(recommendations, user_genres)

if __name__ == "__main__":
    main()