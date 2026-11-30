
import mysql.connector
from dotenv import dotenv_values


# Load database configuration
db = dotenv_values(".env")

# Connect to the movies database
config = {
    "user": db["USER"],
    "password": db["PASSWORD"],
    "host": db["HOST"],
    "database": db["DATABASE"],
    "raise_on_warnings": True #not in .env file
}
db = mysql.connector.connect(**config)
cursor = db.cursor()


# method to execut an inner join on all tables
# iterate over the dataset and output the results to the terminal window
def show_films(cursor, title):

    # inner join query
    cursor.execute("""
        SELECT
            film_name AS Name,
            film_director AS Director,
            genre_name AS Genre,
            studio_name AS 'Studio Name'
        FROM film
        INNER JOIN genre
            ON film.genre_id = genre.genre_id
        INNER JOIN studio
            ON film.studio_id = studio.studio_id
    """)

    # get the results from the cursor object
    films = cursor.fetchall()

    # Display the label
    print("\n  --  {}  --".format(title))
    

    # Display each film
    for film in films:
        print("Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n".format(film[0], film[1], film[2], film[3]))


# 1. Display original films
show_films(cursor, "DISPLAYING FILMS")



# 2. Insert a new film
cursor.execute("""INSERT INTO film (film_name, film_releaseDate, film_runtime, film_director, studio_id, genre_id)
                    VALUES ('Other Mommy', 2026, 93, 'Rob Savage', 2, 1)""")



# Display films after insertion
show_films(cursor, "DISPLAYING FILMS AFTER INSERT")


# 3. Update Alien to Horror
cursor.execute("""
    UPDATE film
    SET genre_id = 1
    WHERE film_name = 'Alien'
""")



# Display films after update
show_films(cursor, "DISPLAYING FILMS AFTER UPDATE")


# 4. Delete Gladiator
cursor.execute("""
    DELETE FROM film
    WHERE film_name = 'Gladiator'
""")



# Display films after deletion
show_films(cursor, "DISPLAYING FILMS AFTER DELETE")


# Close database connection
cursor.close()
#conn.close()
