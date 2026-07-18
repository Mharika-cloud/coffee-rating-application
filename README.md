# ☕ Coffee Rating Application

A complete, production-quality web application built with Streamlit and SQLite for discovering, rating, and managing coffee varieties. This project features a modern, responsive Glassmorphism UI with custom CSS.

## 🌟 Features

- **Home Dashboard:** View community statistics like total votes and the highest-rated coffee.
- **Coffee Ratings:** Browse a visually appealing grid of coffees with their images and descriptions.
- **Real-Time Voting:** Vote for your favorite coffee with instant database updates and UI refresh.
- **Search & Sort:** Easily find coffees by name or sort them by popularity/name.
- **Add & Delete Coffees:** Upload new coffees (including images) to the database or remove existing ones.
- **Premium UI:** Glassmorphism cards, modern gradients, hover effects, and responsive design.

## 🛠️ Technologies Used

- **Frontend:** Streamlit, Custom HTML/CSS (Glassmorphism & animations)
- **Backend:** Python
- **Database:** SQLite (built-in)
- **Libraries:** `streamlit`, `pandas`, `Pillow`, `sqlite3`

## 🚀 Installation & Setup

1. **Clone or Download the Repository**
2. **Navigate to the Project Directory:**
   ```bash
   cd "Coffee Rating Application"
   ```
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Application:**
   ```bash
   python -m streamlit run app.py
   ```

The application will automatically initialize the `coffee_rating.db` SQLite database and seed it with default coffee data and images if it doesn't exist.

## 📸 Screenshots

*(Add screenshots of your application here after running it locally to showcase the UI in your portfolio!)*

## 🔮 Future Improvements

- Add user authentication (Login/Signup) so votes are tied to specific users.
- Add categories for coffee (e.g., Light Roast, Dark Roast, Espresso).
- Implement an admin dashboard for advanced management.
- Add pagination for the coffee list when the database grows large.

---
**Developed as a professional internship submission / portfolio project.**
