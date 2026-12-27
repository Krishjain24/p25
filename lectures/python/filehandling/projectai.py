import shutil
from datetime import datetime
from pathlib import Path

import streamlit as st

# ------------------------------------------------------------------
# Page setup
# ------------------------------------------------------------------
st.set_page_config(page_title="Cozy Files", page_icon="🗂️", layout="centered")

BASE = Path("my_space")  # everything lives safely inside this folder
BASE.mkdir(exist_ok=True)

# Bright, creative palette (purple -> teal gradient on a clean white page)
PURPLE = "#7D2AE8"
VIOLET = "#5A32EA"
TEAL = "#00C4CC"
INK = "#0E1318"
LAVENDER = "#F3EEFF"
MINT = "#E3FAFA"
PEACH = "#FFF0E6"
LINE = "#E8E3F5"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

    .stApp {{ background-color: #FFFFFF; }}
    html, body, [class*="css"], .stMarkdown, label, p {{ font-family: 'Poppins', sans-serif; color: {INK}; }}
    h1, h2, h3 {{ font-family: 'Poppins', sans-serif !important; color: {INK} !important; font-weight: 700 !important; }}
    header[data-testid="stHeader"] {{ background: transparent; }}

    /* ---------- Hero banner ---------- */
    .hero {{
        background: linear-gradient(120deg, {TEAL} 0%, {VIOLET} 55%, {PURPLE} 100%);
        padding: 44px 36px; border-radius: 28px; color: white; text-align: center;
        box-shadow: 0 14px 36px rgba(125,42,232,.28); margin-bottom: 26px;
    }}
    .hero h1 {{ color: white !important; margin: 0 0 10px 0; font-size: 2.3rem; font-weight: 800 !important; }}
    .hero p  {{ margin: 0 auto; font-size: 1.05rem; opacity: .95; max-width: 520px; }}

    /* ---------- Stat tiles ---------- */
    .stat {{
        border-radius: 20px; padding: 18px 18px; text-align: left;
        border: 1px solid {LINE};
    }}
    .stat.a {{ background: {LAVENDER}; }}
    .stat.b {{ background: {MINT}; }}
    .stat.c {{ background: {PEACH}; }}
    .stat .num {{ font-size: 1.9rem; font-weight: 800; color: {INK}; line-height: 1.1; }}
    .stat .lbl {{ font-size: .85rem; color: {INK}; opacity: .65; font-weight: 500; }}

    /* ---------- File / folder cards ---------- */
    .item {{
        background: white; border-radius: 16px; padding: 12px 16px; margin-bottom: 10px;
        border: 1px solid {LINE}; display: flex; justify-content: space-between; align-items: center;
        transition: all .15s ease;
    }}
    .item:hover {{ box-shadow: 0 8px 20px rgba(125,42,232,.14); transform: translateY(-1px); border-color: {PURPLE}; }}
    .item.folder {{ background: {LAVENDER}; }}
    .item .meta {{ color: {PURPLE}; font-size: .8rem; font-weight: 600;
        background: white; padding: 3px 10px; border-radius: 999px; border: 1px solid {LINE}; }}

    /* ---------- Buttons ---------- */
    .stButton > button, .stFormSubmitButton > button {{
        background: linear-gradient(120deg, {VIOLET}, {PURPLE}); color: white; border: none;
        border-radius: 999px; padding: .55rem 1.6rem; font-weight: 600;
        box-shadow: 0 6px 16px rgba(125,42,232,.3);
    }}
    .stButton > button:hover, .stFormSubmitButton > button:hover {{
        background: linear-gradient(120deg, {TEAL}, {VIOLET}); color: white;
    }}
    .stButton > button:disabled {{ background: #D9D4E8; box-shadow: none; color: #fff; }}

    /* ---------- Pill tabs ---------- */
    .stTabs [data-baseweb="tab-list"] {{ gap: 10px; border-bottom: none; }}
    .stTabs [data-baseweb="tab"] {{
        background: {LAVENDER}; border-radius: 999px; padding: 8px 20px;
        border: 1px solid {LINE}; font-weight: 600; color: {INK};
    }}
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(120deg, {VIOLET}, {PURPLE}); color: white !important; border-color: transparent;
    }}
    .stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {{ display: none; }}

    /* ---------- Inputs ---------- */
    .stTextInput input, .stTextArea textarea, div[data-baseweb="select"] > div {{
        border-radius: 14px !important; border: 1.5px solid {LINE} !important; background: white !important;
    }}
    .stTextInput input:focus, .stTextArea textarea:focus {{ border-color: {PURPLE} !important; box-shadow: 0 0 0 3px rgba(125,42,232,.15) !important; }}
    div[data-testid="stForm"] {{ border: 1px solid {LINE}; border-radius: 20px; background: #FCFAFF; padding: 20px; }}
    hr {{ border-color: {LINE} !important; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def resolve(name: str):
    """Turn a typed name into a path inside BASE (blocks '../' tricks)."""
    name = name.strip().strip("/\\")
    if not name:
        return None
    p = (BASE / name).resolve()
    root = BASE.resolve()
    if p == root or root not in p.parents:
        return None
    return p


def rel(p: Path) -> str:
    return str(p.relative_to(BASE))


def all_items():
    return sorted(BASE.rglob("*"), key=lambda p: rel(p).lower())


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def notify(msg: str, icon: str = "✅"):
    st.session_state["flash"] = (msg, icon)
    st.rerun()


def greeting() -> str:
    h = datetime.now().hour
    if h < 12:
        return "Good morning"
    if h < 17:
        return "Good afternoon"
    return "Good evening"


if "flash" in st.session_state:
    msg, icon = st.session_state.pop("flash")
    st.toast(msg, icon=icon)

# ------------------------------------------------------------------
# Header + stats
# ------------------------------------------------------------------
st.markdown(
    f"""
    <div class="hero">
        <h1>What will you organize today?</h1>
        <p>{greeting()}! Create, edit and tidy up your folders and files in one
        colourful, friendly space.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

items = all_items()
folders = [p for p in items if p.is_dir()]
files = [p for p in items if p.is_file()]
total = sum(p.stat().st_size for p in files)

c1, c2, c3 = st.columns(3)
for col, num, lbl, cls in (
    (c1, len(folders), "folders", "a"),
    (c2, len(files), "files", "b"),
    (c3, human_size(total), "stored", "c"),
):
    col.markdown(
        f'<div class="stat {cls}"><div class="num">{num}</div><div class="lbl">{lbl}</div></div>',
        unsafe_allow_html=True,
    )

st.write("")
tab_browse, tab_create, tab_edit, tab_delete = st.tabs(
    ["📂 Browse", "➕ Create", "✏️ Edit", "🗑️ Delete"]
)

# ------------------------------------------------------------------
# Browse
# ------------------------------------------------------------------
with tab_browse:
    st.subheader("Everything you have")
    if not items:
        st.info("It's quiet in here. Head over to **Create** to make your first folder or file! 🌱")
    for p in items:
        depth = len(p.relative_to(BASE).parts) - 1
        indent = "&nbsp;" * 6 * depth
        if p.is_dir():
            count = sum(1 for _ in p.iterdir())
            st.markdown(
                f'<div class="item folder"><span>{indent}📁 <b>{p.name}</b></span>'
                f'<span class="meta">{count} item(s)</span></div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="item"><span>{indent}📄 {p.name}</span>'
                f'<span class="meta">{human_size(p.stat().st_size)}</span></div>',
                unsafe_allow_html=True,
            )

    if files:
        st.divider()
        st.subheader("Peek inside a file")
        pick = st.selectbox("Choose a file to read", [rel(f) for f in files], key="read_pick")
        try:
            st.code((BASE / pick).read_text(encoding="utf-8") or "(this file is empty)", language=None)
        except UnicodeDecodeError:
            st.warning("This doesn't look like a text file, so I can't show it here.")

# ------------------------------------------------------------------
# Create
# ------------------------------------------------------------------
with tab_create:
    parent_options = ["(main space)"] + [rel(f) for f in folders]

    st.subheader("New folder")
    with st.form("new_folder", clear_on_submit=True):
        parent = st.selectbox("Where should it live?", parent_options, key="fo_parent")
        name = st.text_input("Folder name", placeholder="e.g. holiday-photos")
        if st.form_submit_button("Create folder"):
            full = name if parent == "(main space)" else f"{parent}/{name}"
            p = resolve(full) if name.strip() else None
            if p is None:
                st.error("Please enter a valid folder name.")
            elif p.exists():
                st.warning("Oops, something with that name already exists. Try another one!")
            else:
                p.mkdir(parents=True)
                notify(f"Folder '{name}' is ready!", "📁")

    st.divider()
    st.subheader("New file")
    with st.form("new_file", clear_on_submit=True):
        parent = st.selectbox("Where should it live?", parent_options, key="fi_parent")
        fname = st.text_input("File name (with extension)", placeholder="e.g. notes.txt")
        content = st.text_area("What would you like to write?", height=150)
        if st.form_submit_button("Create file"):
            full = fname if parent == "(main space)" else f"{parent}/{fname}"
            p = resolve(full) if fname.strip() else None
            if p is None:
                st.error("Please enter a valid file name.")
            elif p.exists():
                st.warning("That file already exists. Pick a different name!")
            else:
                p.write_text(content, encoding="utf-8")
                notify(f"'{fname}' created!", "📝")

# ------------------------------------------------------------------
# Edit
# ------------------------------------------------------------------
with tab_edit:
    st.subheader("Rename or change things")
    if not items:
        st.info("Nothing to edit yet. Create something first! 🌱")
    else:
        choice = st.selectbox("What would you like to edit?", [rel(p) for p in items], key="edit_pick")
        target = BASE / choice

        if target.is_dir():
            new_name = st.text_input("New folder name", value=target.name, key=f"rn_{choice}")
            if st.button("Rename folder"):
                if not new_name.strip() or "/" in new_name or "\\" in new_name:
                    st.error("Please use a simple name without slashes.")
                elif (target.parent / new_name).exists():
                    st.warning("That name is already taken.")
                else:
                    target.rename(target.parent / new_name)
                    notify("Folder renamed!", "✏️")
        else:
            mode = st.radio(
                "What do you want to do?",
                ["Rename", "Overwrite content", "Add to the end"],
                horizontal=True,
                key=f"mode_{choice}",
            )
            if mode == "Rename":
                new_name = st.text_input("New file name", value=target.name, key=f"fr_{choice}")
                if st.button("Rename file"):
                    if not new_name.strip() or "/" in new_name or "\\" in new_name:
                        st.error("Please use a simple name without slashes.")
                    elif (target.parent / new_name).exists():
                        st.warning("That name is already taken.")
                    else:
                        target.rename(target.parent / new_name)
                        notify("File renamed!", "✏️")
            elif mode == "Overwrite content":
                try:
                    current = target.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    current = ""
                    st.warning("This isn't a plain text file, so I can't edit it here.")
                text = st.text_area("New content", value=current, height=200, key=f"ow_{choice}")
                if st.button("Save changes"):
                    target.write_text(text, encoding="utf-8")
                    notify("Saved!", "💾")
            else:
                extra = st.text_area("What should I add?", height=150, key=f"ap_{choice}")
                if st.button("Add it"):
                    with open(target, "a", encoding="utf-8") as fs:
                        fs.write(extra)
                    notify("Added to your file!", "➕")

# ------------------------------------------------------------------
# Delete
# ------------------------------------------------------------------
with tab_delete:
    st.subheader("Tidy up")
    if not items:
        st.info("Nothing to delete. It's already tidy! ✨")
    else:
        choice = st.selectbox("What would you like to remove?", [rel(p) for p in items], key="del_pick")
        target = BASE / choice

        confirmed = True
        if target.is_dir():
            inside = [p for p in target.rglob("*")]
            if inside:
                n_files = sum(1 for p in inside if p.is_file())
                st.warning(
                    f"This folder isn't empty, it holds {n_files} file(s). "
                    "Deleting it will remove everything inside too."
                )
                confirmed = st.checkbox("Yes, delete the folder and everything in it", key=f"cf_{choice}")

        if st.button("Delete", disabled=not confirmed):
            if target.is_dir():
                shutil.rmtree(target)  # removes folders even when they contain files
            else:
                target.unlink()
            notify(f"'{target.name}' is gone.", "🧹")

st.write("")
st.caption("Made with care 💜  ·  everything is stored in the 'my_space' folder next to this app")

