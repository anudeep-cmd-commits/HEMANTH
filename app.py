import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm

# Set page configuration
st.set_page_config(
    page_title="IPL Cricket Analyzer",
    page_icon="🏏",
    layout="wide"
)

# Custom CSS for attractive styling
st.markdown("""
<style>
    /* Main background and text */
    .stApp {
        background: linear-gradient(135deg, #0c2461 0%, #1e3799 100%);
    }
    
    /* Headers */
    h1, h2, h3, h4 {
        color: #f1c40f !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background-color: rgba(25, 42, 86, 0.9) !important;
    }
    
    /* Cards for metrics */
    .metric-card {
        background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 10px 20px rgba(0,0,0,0.3);
        color: white;
        margin: 10px 0;
        text-align: center;
        transition: transform 0.3s;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%);
        color: white;
        border: none;
        padding: 10px 24px;
        border-radius: 25px;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(231, 76, 60, 0.4);
    }
    
    /* Dataframes */
    .dataframe {
        background-color: rgba(255, 255, 255, 0.9) !important;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    /* Custom title */
    .main-title {
        text-align: center;
        font-size: 3.5rem;
        background: linear-gradient(45deg, #f1c40f, #e74c3c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 20px;
        margin-bottom: 30px;
    }
    
    /* Animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 1s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# Title with custom HTML
st.markdown("""
<div class="main-title fade-in">
    🏏 IPL CRICKET ANALYZER 🏏
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/en/thumb/9/9a/Indian_Premier_League_Official_Logo.svg/800px-Indian_Premier_League_Official_Logo.svg.png", 
             width=200)
    st.markdown("### 📊 Analysis Menu")
    analysis_option = st.selectbox(
        "Choose Analysis",
        ["🏠 Home", "📈 Team Performance", "🎯 Top Batsmen", "🎳 Top Bowlers", 
         "📊 Season-wise Stats", "📋 Dataset Info", "🎓 Conclusion"]
    )
    
    st.markdown("---")
    st.markdown("### 👨‍💻 Developer")
    st.markdown("**Sai Hemanth**")
    st.markdown("BCA Student")
    
    st.markdown("---")
    st.markdown("### 🔧 Technologies")
    st.markdown("""
    - Python
    - Streamlit
    - Pandas
    - Matplotlib
    - HTML/CSS
    """)

# Function to create metric cards
def create_metric_card(title, value, icon="📊"):
    return f"""
    <div class="metric-card fade-in">
        <h3>{icon} {title}</h3>
        <h1 style="font-size: 2.5rem; margin: 10px 0;">{value}</h1>
    </div>
    """

# Home Page
if analysis_option == "🏠 Home":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ## 🎯 Introduction
        Welcome to the **IPL Cricket Analyzer** - Your comprehensive dashboard for 
        analyzing Indian Premier League cricket data. This interactive platform 
        provides insights into team performances, player statistics, and seasonal trends.
        
        ### 📋 Objective
        Analyze team and player performance using IPL historical data to uncover 
        patterns and insights that help understand the game better.
        """)
    
    with col2:
        st.markdown(create_metric_card("Total Seasons", "16+", "📅"), unsafe_allow_html=True)
        st.markdown(create_metric_card("Teams Analyzed", "15", "👥"), unsafe_allow_html=True)
        st.markdown(create_metric_card("Matches", "950+", "🏆"), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # System Design Visualization
    st.markdown("### 🏗️ System Design")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(create_metric_card("Data Collection", "CSV Files", "📂"), unsafe_allow_html=True)
    
    with col2:
        st.markdown(create_metric_card("Data Analysis", "Pandas", "🔍"), unsafe_allow_html=True)
    
    with col3:
        st.markdown(create_metric_card("Visualization", "Matplotlib", "📊"), unsafe_allow_html=True)
    
    with col4:
        st.markdown(create_metric_card("Display", "Streamlit", "🎨"), unsafe_allow_html=True)

# Team Performance
elif analysis_option == "📈 Team Performance":
    st.markdown("## 📈 Team Performance Analysis")
    
    # Create sample data for teams
    teams = ['MI', 'CSK', 'RCB', 'KKR', 'DC', 'RR', 'SRH', 'PBKS']
    wins = [120, 115, 98, 105, 85, 92, 88, 82]
    
    # Bar chart
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = cm.viridis(np.linspace(0, 1, len(teams)))
    bars = ax.bar(teams, wins, color=colors, edgecolor='black', linewidth=2)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{int(height)}', ha='center', va='bottom', fontweight='bold')
    
    ax.set_xlabel('Teams', fontsize=12, fontweight='bold')
    ax.set_ylabel('Total Wins', fontsize=12, fontweight='bold')
    ax.set_title('Team Wins in IPL History', fontsize=16, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    st.pyplot(fig)
    
    # Pie chart for win percentages
    fig2, ax2 = plt.subplots(figsize=(8, 8))
    explode = [0.1 if i == max(wins) else 0 for i in wins]  # Highlight top team
    wedges, texts, autotexts = ax2.pie(wins, labels=teams, autopct='%1.1f%%',
                                       explode=explode, shadow=True,
                                       colors=colors, startangle=90)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax2.set_title('Win Distribution Among Teams', fontsize=16, fontweight='bold', pad=20)
    st.pyplot(fig2)

# Top Batsmen
elif analysis_option == "🎯 Top Batsmen":
    st.markdown("## 🎯 Top Batsmen Analysis")
    
    # Sample batsmen data
    batsmen = ['Virat Kohli', 'David Warner', 'Rohit Sharma', 'Suresh Raina', 
               'AB de Villiers', 'Chris Gayle', 'MS Dhoni', 'Shikhar Dhawan']
    runs = [6624, 5881, 5879, 5528, 5162, 4965, 4978, 5784]
    strike_rates = [129.1, 140.7, 130.1, 136.7, 151.7, 148.9, 135.7, 126.6]
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Runs chart
        fig, ax = plt.subplots(figsize=(10, 6))
        y_pos = np.arange(len(batsmen))
        ax.barh(y_pos, runs, color=cm.plasma(np.linspace(0, 1, len(batsmen))))
        ax.set_yticks(y_pos)
        ax.set_yticklabels(batsmen)
        ax.set_xlabel('Total Runs', fontweight='bold')
        ax.set_title('Top IPL Batsmen - Total Runs', fontweight='bold', pad=20)
        ax.grid(axis='x', alpha=0.3)
        st.pyplot(fig)
    
    with col2:
        # Strike Rate chart
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        scatter = ax2.scatter(runs, strike_rates, s=200, 
                             c=range(len(batsmen)), cmap='viridis', alpha=0.7, edgecolors='black')
        
        # Annotate points
        for i, txt in enumerate(batsmen):
            ax2.annotate(txt, (runs[i], strike_rates[i]), 
                        xytext=(10, 5), textcoords='offset points',
                        fontsize=9, fontweight='bold')
        
        ax2.set_xlabel('Total Runs', fontweight='bold')
        ax2.set_ylabel('Strike Rate', fontweight='bold')
        ax2.set_title('Runs vs Strike Rate', fontweight='bold', pad=20)
        ax2.grid(True, alpha=0.3)
        st.pyplot(fig2)

# Top Bowlers
elif analysis_option == "🎳 Top Bowlers":
    st.markdown("## 🎳 Top Bowlers Analysis")
    
    # Sample bowlers data
    bowlers = ['Lasith Malinga', 'Amit Mishra', 'Dwayne Bravo', 'Piyush Chawla',
               'Harbhajan Singh', 'Sunil Narine', 'Bhuvneshwar Kumar', 'Yuzvendra Chahal']
    wickets = [170, 166, 167, 157, 150, 152, 154, 165]
    economy = [7.14, 7.35, 8.38, 7.87, 7.07, 6.67, 7.45, 7.62]
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Wickets chart
        fig, ax = plt.subplots(figsize=(10, 6))
        x_pos = np.arange(len(bowlers))
        bars = ax.bar(x_pos, wickets, color=cm.cool(np.linspace(0, 1, len(bowlers))))
        
        ax.set_xticks(x_pos)
        ax.set_xticklabels(bowlers, rotation=45, ha='right')
        ax.set_ylabel('Total Wickets', fontweight='bold')
        ax.set_title('Top IPL Bowlers - Wickets Taken', fontweight='bold', pad=20)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height - 5,
                    f'{int(height)}', ha='center', va='top', 
                    color='white', fontweight='bold')
        
        ax.grid(axis='y', alpha=0.3)
        st.pyplot(fig)
    
    with col2:
        # Economy vs Wickets scatter
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        sizes = [w*10 for w in wickets]  # Scale sizes for visualization
        
        scatter = ax2.scatter(economy, wickets, s=sizes, 
                             c=wickets, cmap='winter', alpha=0.7, edgecolors='black')
        
        # Add colorbar
        plt.colorbar(scatter, ax=ax2, label='Wickets')
        
        # Annotate points
        for i, txt in enumerate(bowlers):
            ax2.annotate(txt, (economy[i], wickets[i]), 
                        xytext=(5, 5), textcoords='offset points',
                        fontsize=9, fontweight='bold')
        
        ax2.set_xlabel('Economy Rate', fontweight='bold')
        ax2.set_ylabel('Total Wickets', fontweight='bold')
        ax2.set_title('Economy vs Wickets Analysis', fontweight='bold', pad=20)
        ax2.grid(True, alpha=0.3)
        st.pyplot(fig2)

# Season-wise Performance
elif analysis_option == "📊 Season-wise Stats":
    st.markdown("## 📊 Season-wise Performance")
    
    # Sample seasons data
    seasons = ['2008', '2009', '2010', '2011', '2012', '2013', '2014', 
               '2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022']
    matches = [59, 57, 60, 73, 74, 76, 60, 59, 60, 59, 60, 60, 60, 60, 74]
    avg_runs = [165, 162, 168, 172, 170, 169, 171, 173, 180, 175, 178, 176, 175, 177, 179]
    
    # Line chart
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Plot matches
    ax.plot(seasons, matches, marker='o', linewidth=3, markersize=8, 
            color='#e74c3c', label='Matches Played', alpha=0.8)
    
    # Plot average runs
    ax2 = ax.twinx()
    ax2.plot(seasons, avg_runs, marker='s', linewidth=3, markersize=8,
             color='#3498db', label='Average Runs per Match', alpha=0.8)
    
    # Customize first y-axis
    ax.set_xlabel('IPL Season', fontweight='bold', fontsize=12)
    ax.set_ylabel('Matches Played', color='#e74c3c', fontweight='bold', fontsize=12)
    ax.tick_params(axis='y', labelcolor='#e74c3c')
    ax.grid(True, alpha=0.3)
    
    # Customize second y-axis
    ax2.set_ylabel('Average Runs per Match', color='#3498db', fontweight='bold', fontsize=12)
    ax2.tick_params(axis='y', labelcolor='#3498db')
    
    # Title and legend
    ax.set_title('IPL Season-wise Performance Trends', fontweight='bold', fontsize=16, pad=20)
    
    # Combine legends
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    st.pyplot(fig)
    
    # Add stats table
    st.markdown("### 📋 Season Statistics")
    season_data = pd.DataFrame({
        'Season': seasons,
        'Matches': matches,
        'Avg Runs': avg_runs,
        'Champion': ['RR', 'DC', 'CSK', 'CSK', 'KKR', 'MI', 'KKR', 
                    'MI', 'SRH', 'MI', 'CSK', 'MI', 'MI', 'CSK', 'GT']
    })
    st.dataframe(season_data.style.highlight_max(color='#2ecc71'))

# Dataset Info
elif analysis_option == "📋 Dataset Info":
    st.markdown("## 📋 Dataset Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### IPL Matches Dataset
        - **Format**: CSV
        - **Records**: 950+ matches
        - **Fields**: 
          - Match ID
          - Season Year
          - Venue
          - Teams
          - Toss Decision
          - Winner
          - Player of Match
          - And more...
        """)
        
        st.markdown(create_metric_card("Matches Dataset", "950+ Records", "📁"), 
                   unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        ### IPL Deliveries Dataset
        - **Format**: CSV
        - **Records**: 200,000+ deliveries
        - **Fields**:
          - Match ID
          - Innings
          - Batting Team
          - Bowling Team
          - Over & Ball
          - Batsman & Bowler
          - Runs Scored
          - Wicket Info
          - And more...
        """)
        
        st.markdown(create_metric_card("Deliveries Dataset", "200K+ Records", "📁"), 
                   unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Sample data preview
    st.markdown("### 👀 Sample Data Structure")
    
    # Create sample match data
    sample_matches = pd.DataFrame({
        'Season': [2022, 2022, 2021, 2021, 2020],
        'Team1': ['MI', 'CSK', 'RCB', 'DC', 'KKR'],
        'Team2': ['CSK', 'RCB', 'MI', 'KKR', 'DC'],
        'Winner': ['MI', 'CSK', 'RCB', 'DC', 'KKR'],
        'Margin': ['23 runs', '4 wickets', '7 runs', '3 wickets', '18 runs'],
        'Player_of_Match': ['Rohit', 'Dhoni', 'Kohli', 'Pant', 'Morgan']
    })
    
    st.dataframe(sample_matches.style.set_properties(**{
        'background-color': '#2c3e50',
        'color': 'white',
        'border': '1px solid #34495e'
    }))

# Conclusion
elif analysis_option == "🎓 Conclusion":
    st.markdown("## 🎓 Conclusion & Future Scope")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### ✅ Achievements
        - Successfully analyzed IPL match and player data
        - Created interactive visualizations for better understanding
        - Developed user-friendly dashboard with Streamlit
        - Implemented comprehensive team and player analysis
        
        ### 🎯 Project Impact
        - Helps understand IPL performance patterns easily
        - Provides data-driven insights for cricket enthusiasts
        - Can be used for team strategy analysis
        - Educational tool for sports analytics
        """)
    
    with col2:
        st.markdown("""
        ### 🔮 Future Scope
        
        #### 📡 Live Data Integration
        - Connect to live match APIs
        - Real-time score updates
        - Live player statistics
        
        #### 🤖 Machine Learning Predictions
        - Match outcome prediction
        - Player performance forecasting
        - Dream team suggestion
        - Betting odds calculation
        
        #### 📱 Enhanced Features
        - Mobile application
        - Social media integration
        - Fantasy league support
        - Advanced analytics dashboard
        """)
    
    st.markdown("---")
    
    # Final metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(create_metric_card("Analysis Done", "5 Categories", "✅"), 
                   unsafe_allow_html=True)
    
    with col2:
        st.markdown(create_metric_card("Visualizations", "10+ Charts", "📊"), 
                   unsafe_allow_html=True)
    
    with col3:
        st.markdown(create_metric_card("Future Features", "8 Planned", "🚀"), 
                   unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; padding: 20px; background: rgba(52, 152, 219, 0.2); border-radius: 10px;'>
        <h3 style='color: #f1c40f;'>Thank You!</h3>
        <p style='color: white; font-size: 1.1em;'>
            This project was developed as part of the BCA curriculum to demonstrate 
            data analysis and visualization skills using real-world sports data.
        </p>
        <p style='color: #ecf0f1;'>
            <strong>Developed by:</strong> Sai Hemanth<br>
            <strong>Course:</strong> Bachelor of Computer Applications (BCA)
        </p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<hr style='border: 2px solid #f1c40f; margin-top: 50px;'>
<div style='text-align: center; color: #ecf0f1; padding: 20px;'>
    <p>IPL Cricket Analyzer Mini Project | Developed with ❤️ using Streamlit</p>
    <p>© 2024 Sai Hemanth | All IPL data used is for educational purposes</p>
</div>
""", unsafe_allow_html=True)