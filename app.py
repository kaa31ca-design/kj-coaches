import streamlit as st
st.set_page_config(page_title="KJ COACHES", page_icon="⚽")

training_plan = {
    1: "Fitness: 10 min jog + 20 push-ups + Juggling 50 touches",
    2: "Ball Control: First touch 15 mins + Cone dribbling",
    3: "Passing: 50 short passes + 20 long passes",
    4: "Shooting: 20 shots on target + Finishing drill",
    5: "Dribbling: 1v1 moves + Speed dribbling",
    6: "Fitness: Sprint 10x 30m + Core workout",
    7: "REST: Light juggling + Watch match highlights",
    8: "Ball Control: Weak foot control + Juggling 100 touches",
    9: "Passing: One-touch passing + Through balls",
    10: "Dribbling: Tight space dribbling + Skill moves",
    11: "Shooting: Volleys + First-time shots",
    12: "Fitness: 15 min jog + Squats 3x15 + Plank 1 min",
    13: "Defending: Tackling + Positioning",
    14: "REST: Stretching + Recovery",
    15: "Shooting: Finishing from crosses + Heading",
    16: "Dribbling: Beat defender 1v1 + Change of pace",
    17: "Passing: Long passes + Switching play",
    18: "Fitness: Sprint intervals + Agility ladder",
    19: "Ball Control: High ball control + Chest + Thigh",
    20: "Shooting: Power shots + Placement shots",
    21: "REST: Light training + Mental focus",
    22: "Match Intelligence: Positioning + Movement off ball",
    23: "Dribbling + Shooting Combo: Dribble then shoot",
    24: "Passing + Movement: Give and go + Overlap runs",
    25: "Fitness: Full match fitness - 30 min run + Sprints",
    26: "Shooting: Penalty kicks + Free kicks",
    27: "1v1 + 2v2 Small Game: Play with friends",
    28: "Full Skills Test: Juggling, Dribbling, Shooting, Passing",
    29: "Match Simulation: Play 30 min game",
    30: "FINAL DAY: Test yourself again + Celebrate!",
}

st.title("⚽ KJ COACHES")
st.markdown("### Created by **Kekeli Joshua**")
st.markdown("30-Day Training + AI Coach | Made in Ghana 🇬🇭")
st.write("---")
name = st.text_input("Your Name")
day = st.number_input("What Day? (1-30)", min_value=1, max_value=30, step=1)
if st.button("SHOW MY TRAINING"):
    st.success(f"Hello {name}! Day {day}: {training_plan[day]}")
st.write("How did training feel?")
col1, col2, col3, col4 = st.columns(4)
if col1.button("Easy"):
    st.info("AI Coach: Too easy? Add 10 more reps tomorrow!")
if col2.button("Good"):
    st.info("AI Coach: Perfect! Stay consistent, champion!")
if col3.button("Tired"):
    st.info("AI Coach: Drink water, sleep early. Go light tomorrow.")
if col4.button("Hard"):
    st.info("AI Coach: Hard means you're growing! Don't quit.")
st.write("---")
st.markdown("**App Created by Kekeli Joshua**")
st.markdown("KJ COACHES © 2026 | Created by Kekeli Joshua for Footballers")
