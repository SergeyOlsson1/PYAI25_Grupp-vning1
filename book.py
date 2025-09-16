# Här kommer alla böcker att sparas
books = {}

# ####################################
# book = {"ISBN": 9789129723946,
#         "title": "Harry Potter och de vises sten",
#         "on_loan": False,
#         "student_id": None
#         }
#
# obs att om on_loan är true så ska student_id vara ett giltligt student-id för den som lånat boken
# ####################################


def create_book(ISBN, title):
    """
    ISBN : int
    title : str

    ret --> bool
    """
    # Här skapar vi en ny book med default att den inte är utlånad (on_loan) och saknar student_id, dvs den är None!

def book_loan(ISBN, student_id):
    """
    ISBN : int
    student_id : int

    ret --> int
    
    0 = OK

    1 = Booken är utlånad redan

    2 = Boken finns inte
    """
    # Här möjliggör vi att låna en bok baserat på student_id

def get_book_data(ISBN):
    """
    ISBN : int

    ret --> tuple
    """
    # Här returnerar vi data om det finns!
    # Formatera som följande:
    # (ISBN, Titel, on_loan, student_id)

def get_loans(student_id):
    """
    student_id : int

    ret --> list
    """    
    # Här returnerar vi alla böcker som en student lånar just nu
    # Vi returnerar en tom lista när studenten inte har några lån
    # Annars returnerar vi en lista med ISBN-nummer


def save_books():
    """
    ret --> None
    """
    # Här ska vi spara dictionary med böcker till fil

def load_books():
    """
    ret --> None
    """
    # Här ska vi läsa in sparade böcker och lägga till i vår dictionary "books"


###########################################
# Till den som implementerar funktionerna #
###########################################
if __name__ == "__main__":
    # Här i skriver ni all kod för att testköra funktionerna ni skapar!
    pass