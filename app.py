import streamlit as st
import database as db
import pandas as pd
import base64
from PIL import Image
import os

# Must be the first streamlit command
st.set_page_config(page_title="Coffee Rating App", page_icon="☕", layout="wide")

# Custom CSS for Glassmorphism and animations
def local_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Global background gradient */
    .stApp {
        background: linear-gradient(135deg, #1e1e1e 0%, #3a2318 100%);
        color: #f5f5f5;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: rgba(30, 30, 30, 0.4) !important;
        backdrop-filter: blur(10px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #ffecd2 !important;
    }
    
    /* Glassmorphism Cards for Markdown */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 20px;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 10px;
    }
    
    /* Specific styling for the coffee display container */
    .coffee-item {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        height: 100%;
        min-height: 400px;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(255, 165, 0, 0.2);
        border: 1px solid rgba(255, 165, 0, 0.3);
    }
    
    /* Card Elements */
    .coffee-img-container {
        width: 100%;
        height: 200px;
        overflow: hidden;
        border-radius: 10px;
        margin-bottom: 15px;
        display: flex;
        justify-content: center;
        align-items: center;
    }
    .coffee-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform 0.5s ease;
    }
    .glass-card:hover .coffee-img {
        transform: scale(1.05);
    }
    
    .coffee-title {
        font-size: 1.4em;
        font-weight: 600;
        margin-bottom: 8px;
        color: #ff9d00;
        line-height: 1.2;
    }
    
    .coffee-desc {
        font-size: 0.9em;
        color: #cccccc;
        margin-bottom: 15px;
        flex-grow: 1;
        line-height: 1.4;
    }
    
    .vote-count {
        font-size: 1.1em;
        font-weight: bold;
        color: #ffecd2;
        margin-bottom: 10px;
    }
    
    /* Primary Buttons (Vote/Add) */
    .stButton>button {
        background: linear-gradient(90deg, #ff8a00, #e52e71);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 5px 15px;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(229, 46, 113, 0.4);
        color: white;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #ff9d00;
    }
    
    /* Form Inputs */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        background: rgba(255, 255, 255, 0.05);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 8px;
    }
    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #ff9d00;
        box-shadow: 0 0 5px rgba(255, 157, 0, 0.5);
    }
    
    /* Streamlit's default container padding adjustment for better card look */
    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        padding: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    </style>
    """, unsafe_allow_html=True)

def get_base64_of_bin_file(bin_file):
    if os.path.exists(bin_file):
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return ""

def main():
    db.init_db()
    local_css()
    
    st.sidebar.title("☕ Navigation")
    page = st.sidebar.radio("Go to", ["Home", "Coffee Ratings", "Add Coffee", "About"])
    
    if page == "Home":
        show_home()
    elif page == "Coffee Ratings":
        show_ratings()
    elif page == "Add Coffee":
        show_add_coffee()
    elif page == "About":
        show_about()

def show_home():
    st.markdown("<h1 style='text-align: center; font-size: 3.5em; margin-bottom: 0;'>☕ Coffee Rating Application</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2em; color: #ff9d00; margin-top: 0; margin-bottom: 40px;'><i>Discover, rate and explore your favourite coffees</i></p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h3>Welcome!</h3>
            <p>Experience the finest selection of coffees. Browse through our carefully curated list, discover new flavors, and vote for your absolute favorites.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        total_votes = db.get_total_votes()
        highest = db.get_highest_rated()
        highest_name = highest['name'] if highest else "N/A"
        highest_votes = highest['votes'] if highest else 0
        
        st.markdown(f"""
        <div class="glass-card">
            <h3>Community Stats</h3>
            <p><b>Total Votes Cast:</b> <span style="color:#ff9d00; font-size: 1.2em;">{total_votes}</span></p>
            <p><b>Highest Rated:</b> <span style="color:#ff9d00; font-size: 1.2em;">{highest_name} ({highest_votes} votes)</span></p>
        </div>
        """, unsafe_allow_html=True)
        
def show_ratings():
    st.title("🌟 Rate Your Favorites")
    
    col_search, col_sort, col_reset = st.columns([2, 1, 1])
    with col_search:
        search_query = st.text_input("🔍 Search coffee by name")
    with col_sort:
        sort_by = st.selectbox("Sort by", ["Popularity", "Name"])
    with col_reset:
        st.write("") 
        st.write("") 
        if st.button("Reset All Votes"):
            db.reset_all_votes()
            st.rerun()
            
    coffees = db.get_all_coffees(sort_by="popularity" if sort_by == "Popularity" else "name")
    
    if search_query:
        coffees = [c for c in coffees if search_query.lower() in c['name'].lower()]
        
    if not coffees:
        st.warning("No coffees found.")
        return

    # Use a grid layout
    cols = st.columns(3)
    
    for idx, coffee in enumerate(coffees):
        col = cols[idx % 3]
        with col:
            img_base64 = get_base64_of_bin_file(coffee['image'])
            img_src = f"data:image/png;base64,{img_base64}" if img_base64 else "https://via.placeholder.com/300x200?text=No+Image"
            
            # Using a container for the card elements
            with st.container():
                st.markdown(f"""
                <div class="glass-card coffee-item">
                    <div class="coffee-img-container">
                        <img src="{img_src}" class="coffee-img" alt="{coffee['name']}">
                    </div>
                    <div class="coffee-title">{coffee['name']}</div>
                    <div class="coffee-desc">{coffee['description']}</div>
                    <div class="vote-count">Votes: {coffee['votes']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                b1, b2 = st.columns(2)
                with b1:
                    if st.button("👍 Vote", key=f"vote_{coffee['id']}", use_container_width=True):
                        db.update_vote(coffee['id'])
                        st.rerun()
                with b2:
                    if st.button("🗑️ Delete", key=f"del_{coffee['id']}", use_container_width=True):
                        db.delete_coffee(coffee['id'])
                        st.rerun()
                st.write("") # Spacer

def show_add_coffee():
    st.title("➕ Add New Coffee")
    
    st.markdown("""
    <div class="glass-card">
        <h3>Submit a Coffee</h3>
        <p>Share your favorite coffee with the community.</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("add_coffee_form"):
        name = st.text_input("Coffee Name")
        description = st.text_area("Short Description")
        uploaded_file = st.file_uploader("Upload Coffee Image", type=["jpg", "jpeg", "png"])
        
        submitted = st.form_submit_button("Add Coffee")
        
        if submitted:
            if not name or not description or not uploaded_file:
                st.error("Please fill all fields and upload an image.")
            else:
                os.makedirs("assets", exist_ok=True)
                image_path = os.path.join("assets", uploaded_file.name)
                with open(image_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                    
                success = db.add_coffee(name, description, image_path)
                if success:
                    st.success(f"'{name}' added successfully!")
                else:
                    st.error("A coffee with this name already exists. Please use a unique name.")

def show_about():
    st.title("ℹ️ About")
    st.markdown("""
    <div class="glass-card">
        <h3>Coffee Rating Application</h3>
        <p>This is a complete internship-level project showcasing a premium web application built with Streamlit, Python, and SQLite.</p>
        <p><b>Features:</b></p>
        <ul>
            <li>Responsive Glassmorphism UI</li>
            <li>Dynamic Database Interactions</li>
            <li>Real-time Voting and Sorting</li>
            <li>Search and Management functionality</li>
        </ul>
        <p>Developed for an internship submission.</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
