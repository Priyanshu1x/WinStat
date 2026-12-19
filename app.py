import streamlit as st
import joblib
import pandas as pd

# 1. Load your saved model
pipe = joblib.load('odi_win_predictor.pkl')

st.set_page_config(page_title='ODI Cricket Win Predictor', page_icon='🏏')
st.title('🏏 ODI Cricket Win Predictor')

# 2. Teams and cities (with 'Other' added for unknown venues)
teams = sorted([
    'Zimbabwe', 'Ireland', 'West Indies', 'Bangladesh', 'Sri Lanka',
    'Pakistan', 'England', 'South Africa', 'New Zealand', 'India', 'Australia'
])

cities = sorted([
    'Grenada', 'Pune', 'Kandy', 'Hambantota', 'Barbados', 'Nagpur',
    'Centurion', 'Cardiff', 'Port Elizabeth', 'Chittagong', 'Visakhapatnam',
    'Jaipur', 'Hamilton', 'Rawalpindi', 'Bridgetown'
]) + ['Other']

# 3. User Inputs
col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox('Batting Team (Chasing)', teams, index=teams.index('India'))
with col2:
    bowling_team = st.selectbox('Bowling Team (Defending)', teams, index=teams.index('Australia'))

col3, col4 = st.columns(2)
with col3:
    city = st.selectbox('City', cities, index=cities.index('Pune'))
with col4:
    year = st.number_input('Match Year', min_value=2000, max_value=2030, value=2026)

target = st.number_input('Target Score', min_value=50, max_value=500, value=310)

col5, col6, col7 = st.columns(3)
with col5:
    score = st.number_input('Current Score', min_value=0, max_value=500, value=274)
with col6:
    overs = st.number_input('Overs Completed', min_value=0.0, max_value=49.5, value=46.0, step=0.1, format="%.1f")
with col7:
    wickets = st.number_input('Wickets Lost', min_value=0, max_value=9, value=6)

# 4. Predict Button with Edge-Case Handling
if st.button('Predict Win Probability', type='primary'):
    # Convert cricket overs (e.g., 46.3 -> 46 overs + 3 balls)
    full_overs = int(overs)
    extra_balls = round((overs - full_overs) * 10)

    # Edge Case 1: Same team selected
    if batting_team == bowling_team:
        st.error('Batting Team and Bowling Team cannot be the same.')

    # Edge Case 2: Invalid cricket decimal (e.g., .6, .7, .8, .9)
    elif extra_balls > 5:
        st.error('Invalid overs format. Decimal part must be between .0 and .5 (e.g., 46.3).')

    # Edge Case 3: Chasing team has already reached or passed the target
    elif score >= target:
        st.success(f'🏆 {batting_team} has already won the match! (100% - 0%)')

    # Edge Case 4: Match hasn't started yet (0.0 overs)
    elif full_overs == 0 and extra_balls == 0:
        st.warning('Enter at least 0.1 overs completed to calculate current run rate.')

    # Normal in-progress match prediction
    else:
        balls_bowled = (full_overs * 6) + extra_balls
        run_left = target - score
        ball_left = 300 - balls_bowled
        wkt_left = 10 - wickets
        crr = (score * 6) / balls_bowled
        rrr = (run_left * 6) / ball_left

        input_df = pd.DataFrame({
            'city': [city],
            'batting_team': [batting_team],
            'bowling_team': [bowling_team],
            'total_score': [target],
            'run_left': [run_left],
            'ball_left': [ball_left],
            'wkt_left': [wkt_left],
            'RRR': [rrr],
            'CRR': [crr],
            'year': [year]
        })

        result = pipe.predict_proba(input_df)[0]
        bat_prob = round(result[1] * 100, 1)
        bowl_prob = round(result[0] * 100, 1)

        st.divider()
        res_col1, res_col2 = st.columns(2)
        res_col1.metric(label=f'{batting_team} Win Probability', value=f'{bat_prob}%')
        res_col2.metric(label=f'{bowling_team} Win Probability', value=f'{bowl_prob}%')

        st.progress(int(round(bat_prob)))
        st.caption(f'Match Situation: Need {run_left} runs from {ball_left} balls | CRR: {crr:.2f} | RRR: {rrr:.2f}')
