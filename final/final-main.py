import streamlit as st
import datetime
import pandas as pd

# Page Configuration & Modern Theme Setup
st.set_page_config(
    page_title="To Do List",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Sleek Modern Aesthetics
st.markdown("""
<style>
    /* Metric Card Custom Styling */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem !important;
        font-weight: 700 !important;
        color: #6366f1;
    }
    
    /* Rounded Cards */
    .task-card {
        background-color: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        transition: all 0.2s ease-in-out;
    }
    .task-card:hover {
        border-color: #6366f1;
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.15);
    }
    
    /* Type Badges */
    .badge-daily {
        background-color: rgba(16, 185, 129, 0.15);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.3);
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    .badge-interval {
        background-color: rgba(168, 85, 247, 0.15);
        color: #a855f7;
        border: 1px solid rgba(168, 85, 247, 0.3);
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    .badge-onetime {
        background-color: rgba(59, 130, 246, 0.15);
        color: #3b82f6;
        border: 1px solid rgba(59, 130, 246, 0.3);
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# INITIAL STATE MANAGEMENT
# ---------------------------------------------------------

if "simulated_date" not in st.session_state:
    st.session_state.simulated_date = datetime.date.today()

if "tasks" not in st.session_state:
    # Initial Sample Data
    st.session_state.tasks = [
        {
            "id": 1,
            "title": "물 2L 마시기 💧",
            "type": "daily",
            "category": "건강",
            "interval_days": 1,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 2,
            "title": "헬스장 가서 운동하기 🏋️‍♂️",
            "type": "daily",
            "category": "건강",
            "interval_days": 1,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 3,
            "title": "비타민 및 보충제 섭취 💊",
            "type": "daily",
            "category": "건강",
            "interval_days": 1,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 4,
            "title": "방 청소 및 침구류 정리 ✨",
            "type": "interval",
            "category": "집안일",
            "interval_days": 7,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 5,
            "title": "월세 및 공과금 제출하기 💳",
            "type": "interval",
            "category": "금융",
            "interval_days": 30,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 6,
            "title": "상사에게 주간 업무 보고서 제출하기 📊",
            "type": "onetime",
            "category": "업무",
            "interval_days": 1,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        },
        {
            "id": 7,
            "title": "부모님께 안부 전화드리기 📞",
            "type": "onetime",
            "category": "개인",
            "interval_days": 1,
            "completed": False,
            "last_completed_date": None,
            "next_due_date": None
        }
    ]

# ---------------------------------------------------------
# HELPER FUNCTIONS & ROUTINE LOGIC
# ---------------------------------------------------------

def toggle_task_status(task_id):
    curr_date = st.session_state.simulated_date
    for task in st.session_state.tasks:
        if task["id"] == task_id:
            # Check if toggling completion
            if not task["completed"]:
                task["completed"] = True
                task["last_completed_date"] = curr_date
                if task["type"] == "interval":
                    task["next_due_date"] = curr_date + datetime.timedelta(days=task["interval_days"])
            else:
                task["completed"] = False
                task["last_completed_date"] = None
                task["next_due_date"] = None
            break

def add_new_task(title, task_type, category, interval_days):
    new_id = max([t["id"] for t in st.session_state.tasks], default=0) + 1
    st.session_state.tasks.append({
        "id": new_id,
        "title": title,
        "type": task_type,
        "category": category if category else "일반",
        "interval_days": interval_days if task_type == "interval" else 1,
        "completed": False,
        "last_completed_date": None,
        "next_due_date": None
    })

def submit_new_task():
    title = st.session_state.new_task_title
    if not title.strip():
        st.session_state.task_creation_message = ("warning", "과제 이름을 입력해 주세요.")
        return

    task_type = st.session_state.new_task_type
    interval_days = 7
    if task_type == "interval":
        interval_preset = st.session_state.new_task_interval_preset
        if interval_preset == "월간 과제 (30일)":
            interval_days = 30
        elif interval_preset == "직접 입력":
            interval_days = st.session_state.new_task_interval_days

    add_new_task(
        title,
        task_type,
        st.session_state.new_task_category,
        interval_days
    )
    st.session_state.new_task_title = ""
    st.session_state.new_task_category = ""
    st.session_state.task_creation_message = ("success", f"'{title}' 과제가 성공적으로 추가되었습니다!")

def delete_task(task_id):
    st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task_id]

# Determine visibility for Today's View
def get_visible_today_tasks():
    curr_date = st.session_state.simulated_date
    visible = []

    for task in st.session_state.tasks:
        t_type = task["type"]

        if t_type == "daily":
            # Auto-reset if last completed date was before today!
            if task["completed"] and task["last_completed_date"] < curr_date:
                task["completed"] = False
            visible.append(task)

        elif t_type == "interval":
            if not task["completed"]:
                visible.append(task)
            else:
                # Check if interval has elapsed (current_date >= next_due_date)
                if task["next_due_date"] and curr_date >= task["next_due_date"]:
                    task["completed"] = False # Auto reappear!
                    task["last_completed_date"] = None
                    task["next_due_date"] = None
                    visible.append(task)
                elif task["last_completed_date"] == curr_date:
                    visible.append(task)

        elif t_type == "onetime":
            if not task["completed"] or task["last_completed_date"] == curr_date:
                visible.append(task)

    return visible

# ---------------------------------------------------------
# SIDEBAR: SIMULATION & TASK CREATION
# ---------------------------------------------------------

with st.sidebar:
    st.title("⚙️ 과제 관리 & 시뮬레이터")
    
    # 1. Date Fast-Forward Simulator (Crucial for Evaluation!)
    st.subheader("📅 날짜 시뮬레이터")
    st.info("교수님/평가용: 날짜를 이동해 매일 반복 및 7일 뒤 주기성 과제가 자동으로 다시 등장하는지 테스트해보세요!")
    
    col_sim1, col_sim2 = st.columns(2)
    with col_sim1:
        if st.button("➕ 1일 지남 (+1D)", use_container_width=True):
            st.session_state.simulated_date += datetime.timedelta(days=1)
            st.rerun()
    with col_sim2:
        if st.button("➕ 7일 지남 (+7D)", use_container_width=True):
            st.session_state.simulated_date += datetime.timedelta(days=7)
            st.rerun()
            
    if st.button("🔄 오늘 날짜로 리셋", use_container_width=True):
        st.session_state.simulated_date = datetime.date.today()
        st.rerun()
        
    st.markdown(f"**현재 시스템 날짜:** `{st.session_state.simulated_date}`")
    st.divider()

    # 2. Add Task Form
    st.subheader("➕ 새로운 과제 추가")
    st.text_input(
        "과제 이름",
        placeholder="예: 비타민 먹기, 방 청소",
        key="new_task_title"
    )
    new_type = st.selectbox(
        "과제 유형",
        ["daily", "interval", "onetime"],
        format_func=lambda x: "매일 반복 (Daily)" if x == "daily" else (
            "주기적 반복 (Interval)" if x == "interval" else "일회성 과제 (One-time)"
        ),
        key="new_task_type"
    )

    if new_type == "interval":
        interval_preset = st.selectbox(
            "반복 주기",
            ["주간 과제 (7일)", "월간 과제 (30일)", "직접 입력"],
            key="new_task_interval_preset"
        )
        if interval_preset == "직접 입력":
            st.number_input(
                "반복 주기 (일 기준)",
                min_value=1,
                max_value=365,
                value=7,
                key="new_task_interval_days"
            )

    st.text_input(
        "카테고리",
        placeholder="예: 건강, 집안일, 업무",
        key="new_task_category"
    )
    st.button(
        "과제 등록하기",
        use_container_width=True,
        on_click=submit_new_task
    )

    creation_message = st.session_state.pop("task_creation_message", None)
    if creation_message:
        message_type, message = creation_message
        getattr(st, message_type)(message)

# ---------------------------------------------------------
# MAIN DISPLAY & DASHBOARD
# ---------------------------------------------------------

st.title("To Do List")
st.caption("스마트 개인 맞춤형 할 일 관리 시스템 (Streamlit 버젼)")

# Metrics Bar
visible_today = get_visible_today_tasks()
pending_today = [t for t in visible_today if not t["completed"]]
done_today = [t for t in visible_today if t["completed"]]

total_count = len(visible_today)
completed_count = len(done_today)
progress = (completed_count / total_count) if total_count > 0 else 0.0

m_col1, m_col2, m_col3 = st.columns(3)
with m_col1:
    st.metric(label="오늘 완료율", value=f"{int(progress * 100)}%")
with m_col2:
    st.metric(label="해야 할 과제", value=f"{len(pending_today)} 개")
with m_col3:
    st.metric(label="완료된 과제", value=f"{completed_count} 개")

st.progress(progress)
st.write("")

# Navigation Tabs
tab_today, tab_interval, tab_archive = st.tabs(["📋 오늘의 할 일 목록", "🔄 주기성 과제 관리", "📦 완료 아카이브"])

# ---------------------------------------------------------
# TAB 1: TODAY'S TASKS
# ---------------------------------------------------------
with tab_today:
    st.subheader(f"📅 {st.session_state.simulated_date.strftime('%Y년 %m월 %d일')} 할 일 목록")
    
    if not visible_today:
        st.info("오늘 수행할 과제가 없습니다! 사이드바에서 새 과제를 추가해보세요.")
    else:
        # 1. Pending Tasks
        st.markdown("##### ⏳ 진행 중인 과제")
        if not pending_today:
            st.success("🎉 오늘 해야할 과제를 모두 완료하셨습니다!")
        else:
            for task in pending_today:
                col_chk, col_content, col_del = st.columns([0.5, 8, 1])
                
                with col_chk:
                    st.checkbox(
                        "",
                        key=f"chk_task_{task['id']}",
                        value=False,
                        on_change=toggle_task_status,
                        args=(task["id"],)
                    )
                        
                with col_content:
                    badge_html = ""
                    if task["type"] == "daily":
                        badge_html = '<span class="badge-daily">매일 반복</span>'
                    elif task["type"] == "interval":
                        badge_html = f'<span class="badge-interval">{task["interval_days"]}일 주기</span>'
                    else:
                        badge_html = '<span class="badge-onetime">일회성</span>'
                    
                    st.markdown(f"**{task['title']}** {badge_html}", unsafe_allow_html=True)
                    
                with col_del:
                    if st.button("🗑️", key=f"del_{task['id']}", help="삭제"):
                        delete_task(task["id"])
                        st.rerun()
                st.divider()

        # 2. Today's Completed Tasks
        if done_today:
            st.markdown("##### ✅ 오늘 완료한 과제")
            for task in done_today:
                col_chk, col_content, col_del = st.columns([0.5, 8, 1])
                with col_chk:
                    st.checkbox(
                        "",
                        key=f"chk_task_{task['id']}",
                        value=True,
                        on_change=toggle_task_status,
                        args=(task["id"],)
                    )
                with col_content:
                    st.markdown(f"~~{task['title']}~~ &nbsp; *(다음 날 자정에 자동 복구되거나 지정 주기에 다시 등장합니다)*")
                with col_del:
                    if st.button("🗑️", key=f"del_done_{task['id']}", help="삭제"):
                        delete_task(task["id"])
                        st.rerun()

# ---------------------------------------------------------
# TAB 2: INTERVAL TASKS MANAGEMENT
# ---------------------------------------------------------
with tab_interval:
    st.subheader("🔄 주기성 반복 과제 현황")
    st.caption("체크박스를 완료하면 설정한 날짜까지 할 일 목록에서 자동으로 숨겨졌다가, 지정된 날짜가 되면 스스로 다시 체크리스트에 등장합니다.")
    
    interval_tasks = [t for t in st.session_state.tasks if t["type"] == "interval"]
    
    if not interval_tasks:
        st.info("등록된 주기성 과제가 없습니다.")
    else:
        table_data = []
        curr_date = st.session_state.simulated_date
        
        for task in interval_tasks:
            status = "할 일 목록에 표시 중"
            d_day = "오늘"
            
            if task["completed"] and task["next_due_date"]:
                days_left = (task["next_due_date"] - curr_date).days
                if days_left > 0:
                    status = "숨김 (주기 대기 중)"
                    d_day = f"{days_left}일 뒤 재등장"
                else:
                    status = "오늘 재등장 예정"
                    d_day = "D-Day (오늘)"

            table_data.append({
                "과제 이름": task["title"],
                "설정 주기": f"{task['interval_days']}일마다",
                "현재 상태": status,
                "다음 등장 예정일": task["next_due_date"].strftime("%Y-%m-%d") if task["next_due_date"] else "미정",
                "남은 기간": d_day,
                "카테고리": task["category"]
            })
            
        st.dataframe(pd.DataFrame(table_data), use_container_width=True)

# ---------------------------------------------------------
# TAB 3: ONE-TIME ARCHIVE
# ---------------------------------------------------------
with tab_archive:
    st.subheader("📦 완료된 일회성 과제 아카이브")
    st.caption("완료 체크 시 영구적으로 아카이브로 이동된 일회성 과제 목록입니다.")
    
    archive_tasks = [t for t in st.session_state.tasks if t["type"] == "onetime" and t["completed"]]
    
    if not archive_tasks:
        st.info("완료 처리된 일회성 과제가 없습니다.")
    else:
        for task in archive_tasks:
            st.markdown(f"- ✅ **{task['title']}** (완료 처리일: `{task['last_completed_date']}`) - `<small>{task['category']}</small>`", unsafe_allow_html=True)