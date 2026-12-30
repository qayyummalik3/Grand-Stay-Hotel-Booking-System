GRAND STAY HOTEL BOOKING SYSTEM
Frontend: HTML5, CSS3, Jinja templates
Backend: Python Flask
Database: SQLite

HOW TO RUN (Windows)
1. Install Python 3.
2. Open Command Prompt in this project folder.
3. Create a virtual environment (optional):
   python -m venv venv
   venv\Scripts\activate
4. Install requirements:
   pip install -r requirements.txt
5. Start the project:
   python app.py
6. Open this address in your browser:
   http://127.0.0.1:5000

FEATURES
- Home page with hotel room options
- Booking form with basic validation
- Saves booking information in hotel.db (SQLite)
- View all booking records
- Delete a booking record

PROJECT STRUCTURE
hotel_booking_system/
  app.py
  requirements.txt
  README.txt
  templates/
    base.html
    index.html
    book.html
    bookings.html
  static/
    style.css

NOTE
This is an educational demo. It does not process payments, authenticate hotel staff,
or check live room availability. Change app.secret_key before real deployment.
