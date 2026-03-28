import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="My AI Assistant", layout="wide")
st.title("🤖 เลขาส่วนตัว (Personal Assistant)")

API_URL = "http://127.0.0.1:8000/tasks/"
# --- ส่วนสรุปสถิติ (Dashboard Metrics) ---
st.subheader("📊 สรุปภาพรวม (Task Statistics)")

try:
    response = requests.get(API_URL)
    if response.status_code == 200:
        tasks = response.json()
        
        # คำนวณตัวเลขสถิติ
        total_tasks = len(tasks)
        completed_tasks = len([t for t in tasks if t['is_completed']])
        pending_tasks = total_tasks - completed_tasks
        
        # คำนวณเปอร์เซ็นต์ความสำเร็จ
        success_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        # แสดงผลเป็น Card 3 คอลัมน์
        m1, m2, m3 = st.columns(3)
        m1.metric("งานทั้งหมด", f"{total_tasks} รายการ")
        m2.metric("รอดำเนินการ", f"{pending_tasks} รายการ", delta_color="inverse")
        m3.metric("ความสำเร็จ", f"{success_rate:.1f}%")
        
        # เพิ่มแถบ Progress Bar ให้ดูสวยงาม
        st.progress(success_rate / 100)
        st.divider() # ขีดเส้นคั่นเพื่อให้ดูเป็นระเบียบ
    else:
        st.error("ไม่สามารถดึงข้อมูลมาทำสถิติได้")
except Exception as e:
    st.info("กำลังรอการเชื่อมต่อกับ Backend เพื่อแสดงสถิติ...")
# ส่วนเพิ่มงาน
with st.sidebar:
    st.header("➕ เพิ่มงานใหม่")
    with st.form("task_form"):
        title = st.text_input("หัวข้องาน")
        priority = st.selectbox("ความสำคัญ", ["low", "medium", "high"])
        deadline = st.date_input("กำหนดส่ง")
        submitted = st.form_submit_button("บันทึก")
        
        if submitted and title:
            payload = {"title": title, "priority": priority, "deadline": str(deadline)}
            res = requests.post(API_URL, json=payload)
            if res.status_code == 201:
                st.success("บันทึกสำเร็จ!")
                st.rerun()

# ส่วนแสดงรายการงาน
st.subheader("📋 รายการงานปัจจุบัน")
try:
    response = requests.get(API_URL)
    if response.status_code == 200:
        tasks = response.json()
        for task in tasks:
            with st.expander(f"{'✅' if task['is_completed'] else '⏳'} {task['title']} ({task['priority']})"):
                st.write(f"Deadline: {task['deadline']}")
                if not task['is_completed']:
                    if st.button("ทำเครื่องหมายว่าเสร็จสิ้น", key=task['id']):
                        requests.patch(f"{API_URL}{task['id']}", json={"is_completed": True})
                        st.rerun()
                if st.button("ลบงานนี้", key=f"del_{task['id']}"):
                    requests.delete(f"{API_URL}{task['id']}")
                    st.rerun()
except:
    st.error("กรุณารัน Backend (FastAPI) ก่อนใช้งานหน้าเว็บ")
    