import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# ====================== CONFIG & DATA ======================
st.set_page_config(page_title="SMS - School Management System", layout="wide")

DATA_FILE = "school_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"students": [], "staff": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

if "data" not in st.session_state:
    st.session_state.data = load_data()
    for i, s in enumerate(st.session_state.data["students"]):
        if "Serial No" not in s:
            s["Serial No"] = i + 1
    st.session_state.students = st.session_state.data["students"]
    st.session_state.staff = st.session_state.data["staff"]

students = st.session_state.students
staff = st.session_state.staff

next_serial = max([s.get("Serial No", 0) for s in students], default=0) + 1

# ====================== PROFESSIONAL PEACH/TEA PINK THEME ======================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    body, .stApp {
        font-family: 'Poppins', sans-serif;
        background-color: #f8f9fa;
    }
    
    /* Main container background */
    .main .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }
    
    /* Sidebar - Peach Pink Gradient */
    .css-1d391kg {
        background: linear-gradient(to bottom, #ffb6c1, #ff9999);
        padding-top: 2rem;
    }
    .sidebar-logo {
        text-align: center;
        color: white;
    }
    .sidebar-logo h1 {
        font-size: 4rem;
        margin: 0;
    }
    .sidebar-logo p {
        font-size: 2.4rem;
        font-weight: 700;
        margin: 8px 0;
    }
    .sidebar-logo small {
        font-size: 1.1rem;
        color: #fff0f0;
    }
    
    /* Radio buttons in sidebar */
    div[row-widget] label {
        color: white !important;
        font-weight: 500;
    }
    
    /* Top Action Buttons - Peach Pink */
    .top-buttons {
        display: flex;
        justify-content: center;
        gap: 25px;
        margin: 40px 0 30px 0;
        flex-wrap: wrap;
    }
    .top-btn {
        padding: 16px 40px;
        border: none;
        border-radius: 50px;
        background: linear-gradient(to right, #ff9999, #ffb6c1);
        color: white;
        font-weight: 600;
        font-size: 1.2rem;
        min-width: 160px;
        box-shadow: 0 8px 20px rgba(255, 153, 153, 0.3);
        transition: all 0.3s;
        cursor: pointer;
    }
    .top-btn:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 30px rgba(255, 153, 153, 0.4);
    }
    
    /* Tabs - Peach Pink Active Color */
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
        justify-content: center;
        background-color: #fff;
        padding: 10px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0 30px;
        border-radius: 50px;
        background: #f1f1f1;
        color: #666;
        font-weight: 600;
        font-size: 1.1rem;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(to right, #ff9999, #ffb6c1);
        color: white !important;
        box-shadow: 0 6px 15px rgba(255, 153, 153, 0.4);
    }
    
    /* Form Card */
    .form-card {
        background: white;
        border-radius: 20px;
        padding: 50px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        border: 1px solid #f0e0e0;
        margin: 20px auto;
    }
    .section-title {
        text-align: center;
        font-size: 2.4rem;
        font-weight: 700;
        color: #d63384;
        margin-bottom: 40px;
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 50px;
        padding: 12px 30px;
        font-weight: 600;
        background: linear-gradient(to right, #ff9999, #ffb6c1);
        border: none;
        color: white;
        box-shadow: 0 6px 15px rgba(255, 153, 153, 0.3);
    }
    .stButton>button:hover {
        background: linear-gradient(to right, #ff8080, #ffa6b0);
    }
    
    /* Title */
    h1 {
        text-align: center;
        color: #d63384;
        font-size: 3rem;
        font-weight: 700;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# ====================== SIDEBAR ======================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <h1>🎓</h1>
        <p>SMS</p>
        <small>School Management System</small>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    page = st.radio("Navigation",
                    ["Student Registration", "Staff Management", "Result Card"],
                    label_visibility="collapsed")

# ====================== TOP NAVIGATOR BUTTONS ======================
st.markdown("""
<div class="top-buttons">
    <button class="top-btn">Search Records</button>
    <button class="top-btn">View All</button>
    <button class="top-btn">Update Data</button>
    <button class="top-btn">Delete Entry</button>
</div>
""", unsafe_allow_html=True)

st.markdown("<h1>School Management System</h1>", unsafe_allow_html=True)
st.markdown("---")

# ====================== TABS ======================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📝 Student Registration", 
    "👩‍🏫 Staff Management", 
    "📊 View Records", 
    "🔍 Search", 
    "🏆 Result Card"
])

# ====================== TAB 1: Student Registration ======================
with tab1:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Student Registration Form</h2>', unsafe_allow_html=True)
    
    with st.form("student_form", clear_on_submit=True):
        st.info(f"🔢 Auto-generated Serial No: **{next_serial}**")
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name *")
            roll = st.number_input("Roll No *", min_value=1, step=1)
            dept = st.text_input("Department *")
        with col2:
            phone = st.text_input("Phone Number *")
            gender = st.selectbox("Gender *", ["Male", "Female", "Other"])
            date = st.date_input("Submission Date", value=datetime.today())
        
        colb1, colb2, colb3, colb4 = st.columns(4)
        submitted = colb1.form_submit_button("Register Student", use_container_width=True, type="primary")
        colb2.form_submit_button("Clear Fields", use_container_width=True)
        colb3.form_submit_button("Refresh", use_container_width=True)
        if colb4.form_submit_button("Exit", use_container_width=True):
            st.warning("Closing the application...")
        
        if submitted:
            if any(s.get("Roll No") == roll for s in students):
                st.error("Roll No already exists!")
            elif not (name.strip() and dept.strip() and phone.strip()):
                st.error("Please fill all required fields")
            else:
                students.append({
                    "Serial No": next_serial,
                    "Name": name.strip(),
                    "Roll No": int(roll),
                    "Department": dept.strip(),
                    "Phone Number": phone.strip(),
                    "Gender": gender,
                    "Submission Date": str(date)
                })
                save_data({"students": students, "staff": staff})
                st.success(f"Student registered successfully! Serial No: {next_serial}")
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# ====================== TAB 2: Staff Management ======================
with tab2:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Staff / Teacher Management</h2>', unsafe_allow_html=True)
    
    with st.form("staff_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            s_name = st.text_input("Full Name *")
            s_id = st.number_input("Teacher/Staff ID *", min_value=1000, step=1)
            role = st.text_input("Department / Role *")
        with col2:
            s_phone = st.text_input("Phone Number *")
            s_gender = st.selectbox("Gender *", ["Male", "Female", "Other"])
            s_date = st.date_input("Joining Date", value=datetime.today())
        
        submitted = st.form_submit_button("Register Staff", use_container_width=True, type="primary")
        
        if submitted:
            if any(m.get("Staff ID") == s_id for m in staff):
                st.error("Staff ID already exists!")
            elif not (s_name.strip() and role.strip() and s_phone.strip()):
                st.error("Please fill all required fields")
            else:
                staff.append({
                    "Name": s_name.strip(),
                    "Staff ID": int(s_id),
                    "Department / Role": role.strip(),
                    "Phone Number": s_phone.strip(),
                    "Gender": s_gender,
                    "Joining Date": str(s_date)
                })
                save_data({"students": students, "staff": staff})
                st.success("Staff registered successfully!")
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# ====================== TAB 3: View Records ======================
with tab3:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">View All Records</h2>', unsafe_allow_html=True)
    
    if students:
        st.subheader("📚 Students")
        df_s = pd.DataFrame(students)[["Serial No", "Name", "Roll No", "Department", "Phone Number", "Gender", "Submission Date"]]
        edited_s = st.data_editor(df_s, num_rows="dynamic", use_container_width=True)
        if st.button("💾 Save Changes (Students)", use_container_width=True):
            st.session_state.students = edited_s.to_dict("records")
            save_data({"students": st.session_state.students, "staff": staff})
            st.success("Updated successfully!")
            st.rerun()
    
    if staff:
        st.subheader("👩‍🏫 Staff / Teachers")
        df_st = pd.DataFrame(staff)
        edited_st = st.data_editor(df_st, num_rows="dynamic", use_container_width=True)
        if st.button("💾 Save Changes (Staff)", use_container_width=True):
            st.session_state.staff = edited_st.to_dict("records")
            save_data({"students": students, "staff": st.session_state.staff})
            st.success("Updated successfully!")
            st.rerun()
    
    if not students and not staff:
        st.info("No records available yet.")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ====================== TAB 4: Search ======================
with tab4:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Search Records</h2>', unsafe_allow_html=True)
    
    query = st.text_input("🔍 Search by Name, Roll No, Staff ID, Phone...")
    if query:
        q = query.lower().strip()
        results = []
        for s in students:
            if any(q in str(v).lower() for v in s.values()):
                results.append(("Student", s))
        for m in staff:
            if any(q in str(v).lower() for v in m.values()):
                results.append(("Staff", m))
        
        if results:
            for typ, rec in results:
                st.success(f"**{typ}** | {rec['Name']} | {'Roll: ' + str(rec.get('Roll No')) if typ=='Student' else 'ID: ' + str(rec.get('Staff ID'))}")
                st.json(rec, expanded=False)
        else:
            st.warning("No records found.")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ====================== TAB 5: Result Card ======================
with tab5:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Student Result Card</h2>', unsafe_allow_html=True)
    
    roll = st.number_input("Enter Student Roll No", min_value=1, step=1)
    if st.button("View Result"):
        student = next((s for s in students if s["Roll No"] == roll), None)
        if student:
            show_result(student)
        else:
            st.error("Student not found!")
    
    st.markdown("---")
    st.subheader("All Students (Serial No Order)")
    
    if students:
        for student in sorted(students, key=lambda x: x["Serial No"]):
            with st.expander(f"🆔 Serial {student['Serial No']} | {student['Name']} (Roll: {student['Roll No']})"):
                show_result(student)
    else:
        st.info("No students registered yet.")

    st.markdown('</div>', unsafe_allow_html=True)

def show_result(student):
    st.success("**Result Card - Annual 2025** 🎯")
    st.write(f"**Name:** {student['Name']}")
    st.write(f"**Roll No:** {student['Roll No']}")
    st.write(f"**Department:** {student['Department']}")
    
    st.markdown("### 📊 Marks Obtained")
    st.write("**Mathematics:** 92 / 100")
    st.write("**Physics:** 88 / 100")
    st.write("**Chemistry:** 90 / 100")
    st.write("**English:** 85 / 100")
    st.write("**Urdu:** 89 / 100")
    st.divider()
    st.markdown("**Total:** 444 / 500  |  **Percentage:** 88.8%  |  **Grade:** A+ 🏆")

# Footer
st.markdown("---")
st.caption("🌸 School Management System • Professional • Modern • Built with Streamlit")
