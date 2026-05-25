import streamlit as st

# ==========================================
# STEP 1: PAGE SETUP
# ==========================================
st.set_page_config(page_title="Stealth-Breakout", page_icon="🎮", layout="centered")

st.title("🎮 Stealth-Breakout")
st.write("💻 **PC Users:** Keyboard par **W, A, S, D** dabao!")
st.write("📱 **Mobile Users:** Niche diye gaye buttons tap karo!")

# ==========================================
# STEP 2: GAME MAP IN MEMORY (2D ARRAY)
# ==========================================
if 'map' not in st.session_state:
    st.session_state.map = [
        ["W", "W", "W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "P", " ", "W", " ", " ", " ", " ", " ", "W"],
        ["W", " ", " ", "W", " ", "W", "W", "W", " ", "W"],
        ["W", "W", " ", " ", " ", " ", " ", "W", " ", "W"],
        ["W", " ", " ", "W", "W", "W", " ", "W", " ", "W"],
        ["W", " ", "W", "W", " ", " ", " ", " ", " ", "W"],
        ["W", " ", " ", " ", " ", "W", "W", "W", " ", "W"],
        ["W", "W", "W", "W", " ", "W", " ", " ", " ", "W"],
        ["W", " ", " ", " ", " ", " ", " ", "W", "E", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W", "W", "W"]
    ]
    st.session_state.player_pos = [1, 1]
    st.session_state.game_over = False

# ==========================================
# STEP 3: MOVEMENT ENGINE (LOGIC)
# ==========================================
def move_player(dr, dc):
    if st.session_state.game_over:
        return
        
    r, c = st.session_state.player_pos
    new_r, new_c = r + dr, c + dc
    
    # Check deewar (Collision Check)
    if st.session_state.map[new_r][new_c] != "W":
        # Check jeet (Win Check)
        if st.session_state.map[new_r][new_c] == "E":
            st.session_state.game_over = True
            st.balloons()
        
        # Map update karna
        st.session_state.map[r][c] = " "
        st.session_state.map[new_r][new_c] = "P"
        st.session_state.player_pos = [new_r, new_c]

# ==========================================
# STEP 4: VISUAL RENDER (grid_html)
# ==========================================
grid_html = "<div style='font-family: monospace; font-size: 32px; line-height: 1.1; text-align: center; margin: 20px 0;'>"
for row in st.session_state.map:
    row_str = "".join(row).replace("W", "🧱").replace("P", "🥷").replace(" ", "⬜").replace("E", "🚪")
    grid_html += f"<div>{row_str}</div>"
grid_html += "</div>"

st.markdown(grid_html, unsafe_allow_html=True)

# ==========================================
# STEP 5: CONTROLS (BUTTONS + KEYBOARD)
# ==========================================
st.write("### 🕹️ Controls")

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("⬆️", key="up", shortcut="w"): 
        move_player(-1, 0)
        st.rerun()

col1, col2, col3 = st.columns([2, 1, 2])
with col1:
    if st.button("⬅️", key="left", shortcut="a"): 
        move_player(0, -1)
        st.rerun()
with col3:
    if st.button("➡️", key="right", shortcut="d"): 
        move_player(0, 1)
        st.rerun()

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("⬇️", key="down", shortcut="s"): 
        move_player(1, 0)
        st.rerun()

# Game Over Screen
if st.session_state.game_over:
    st.success("🎉 congratulations!you completed the level!")
    if st.button("🔄 Restart Game"):
        del st.session_state.map
        st.rerun()
