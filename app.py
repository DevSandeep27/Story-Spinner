import streamlit as st
from database import initialize_database, save_story, get_stories, delete_story
from gemini_service import generate_text
from prompts import build_prompt

st.set_page_config(page_title="StorySpinner | AI Story Studio", page_icon="📚", layout="wide")
initialize_database()

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #101426 0%, #17152b 55%, #101426 100%);}
.block-container {padding-top: 2rem; max-width: 1150px;}
.hero {padding: 1.6rem; border: 1px solid #393657; border-radius: 18px;
background: linear-gradient(110deg, #282044, #19243b); margin-bottom: 1.2rem;}
.hero h1 {font-size: 2.5rem; margin-bottom: .2rem;}
.small-muted {color: #b7b5ca;}
</style>
""", unsafe_allow_html=True)

if "result" not in st.session_state:
    st.session_state.result = ""
if "last_genre" not in st.session_state:
    st.session_state.last_genre = "Fantasy"

def go_to_story_studio():
    st.session_state["workspace_page"] = "Story Studio"


with st.sidebar:
    st.title("📚 StorySpinner")
    page = st.radio(
        "Workspace",
        ["Home", "Story Studio", "Character Builder",
         "World Builder", "Plot Generator",
         "Writing Assistant", "My Library"],
        key="workspace_page"
    )
    st.divider()
    st.caption("Powered by Google Gemini")
    st.caption("Your stories are stored in this app's SQLite database.")

if page == "Home":
    st.markdown("<div class='hero'><h1>✨ StorySpinner</h1><p class='small-muted'>Your all-in-one AI-powered creative writing studio.</p></div>", unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Creative tools", "6")
    b.metric("AI engine", "Gemini")
    c.metric("Storage", "SQLite")
    st.subheader("Create something original")
    st.write("Generate stories, design characters and fictional worlds, explore plot twists, and refine your writing in one place.")
    st.button(
    "Open Story Studio",
    type="primary",
    on_click=go_to_story_studio
    )
    st.info("Start with Story Studio in the sidebar. Save any generated story to My Library.")

elif page == "Story Studio":
    st.title("✍️ Story Studio")
    st.write("Generate a story, continue an existing one, or rewrite a draft.")
    action = st.selectbox("What would you like to do?", ["Generate a new story", "Continue an existing story", "Rewrite an existing story"])
    genre = st.selectbox("Genre", ["Fantasy", "Science Fiction", "Mystery", "Thriller", "Horror", "Romance", "Adventure", "Comedy", "Historical Fiction", "Drama"])
    tone = st.selectbox("Tone", ["Cinematic", "Dark", "Humorous", "Emotional", "Suspenseful", "Hopeful", "Whimsical", "Realistic"])
    length = st.select_slider("Story length", options=["Short (300–500 words)", "Medium (600–900 words)", "Long (1000–1500 words)"])
    idea = st.text_area("Your story idea / prompt", placeholder="A young engineer discovers a mysterious signal coming from an abandoned satellite...", height=130)
    existing = ""
    if action != "Generate a new story":
        existing = st.text_area("Paste your existing story", height=180)
    temperature = st.slider("Creativity", 0.1, 1.2, 0.8, 0.1, help="Higher values usually produce more varied, surprising writing.")
    if st.button("✨ Generate with Gemini", type="primary", use_container_width=True):
        if not idea.strip() and not existing.strip():
            st.warning("Please enter a story idea or an existing story.")
        else:
            brief = f"Genre: {genre}\nTone: {tone}\nLength: {length}\nUser idea: {idea}\nExisting story: {existing}"
            task = {"Generate a new story": "Write a complete original story.", "Continue an existing story": "Continue the supplied story naturally. Preserve characters, facts, tone and continuity. Move the plot forward.", "Rewrite an existing story": "Rewrite the supplied story to improve flow, imagery, dialogue and readability while preserving its core events and meaning."}[action]
            with st.spinner("StorySpinner is writing..."):
                try:
                    st.session_state.result = generate_text(build_prompt(task, brief), temperature=temperature, max_tokens=3500)
                    st.session_state.last_genre = genre
                except Exception as e:
                    st.error(str(e))
    if st.session_state.result:
        st.divider()
        st.subheader("Your generated story")
        st.markdown(st.session_state.result)
        default_title = st.text_input("Story title", value="My Story")
        if st.button("💾 Save to My Library"):
            save_story(default_title, st.session_state.last_genre, st.session_state.result)
            st.success("Story saved to your library.")
        st.download_button("Download story as Markdown", st.session_state.result, file_name="storyspinner_story.md", mime="text/markdown")

elif page == "Character Builder":
    st.title("🧙 Character Builder")
    name = st.text_input("Character name (optional)")
    role = st.selectbox("Character role", ["Protagonist", "Antagonist", "Mentor", "Supporting character", "Love interest", "Wildcard"])
    genre = st.selectbox("Story genre", ["Fantasy", "Sci-Fi", "Mystery", "Thriller", "Romance", "Realistic Fiction"])
    traits = st.text_area("Personality, abilities, flaws or background", placeholder="Brave but impulsive; hides a secret; grew up in a remote village...")
    if st.button("Build Character", type="primary"):
        brief = f"Name: {name or 'Invent a suitable name'}\nRole: {role}\nGenre: {genre}\nDetails: {traits}"
        with st.spinner("Creating your character..."):
            try:
                st.session_state.result = generate_text(build_prompt("Create a detailed fictional character profile with appearance, personality, strengths, weaknesses, motivation, backstory, secret and character arc.", brief), 0.8, 1800)
            except Exception as e: st.error(str(e))
    if st.session_state.result: st.markdown(st.session_state.result)

elif page == "World Builder":
    st.title("🌍 World Builder")
    genre = st.selectbox("World genre", ["Fantasy", "Science Fiction", "Post-apocalyptic", "Historical", "Magical Realism", "Horror"])
    concept = st.text_area("Describe your world idea", placeholder="A city built inside the branches of a giant ancient tree...")
    if st.button("Create World", type="primary"):
        with st.spinner("Building your world..."):
            try:
                st.session_state.result = generate_text(build_prompt("Design a richly detailed fictional world. Include geography, climate, cultures, politics, technology or magic system, economy, conflicts, history and interesting locations.", f"Genre: {genre}\nConcept: {concept}"), 0.85, 2500)
            except Exception as e: st.error(str(e))
    if st.session_state.result: st.markdown(st.session_state.result)

elif page == "Plot Generator":
    st.title("🎭 Plot Generator")
    genre = st.selectbox("Genre", ["Mystery", "Fantasy", "Thriller", "Romance", "Sci-Fi", "Horror", "Adventure"])
    seed = st.text_area("Starting idea", placeholder="A detective receives letters describing crimes that haven't happened yet...")
    plot_type = st.selectbox("Plot structure", ["Three-act structure", "Hero's journey", "Whodunit mystery", "Revenge arc", "Coming-of-age", "Unexpected / experimental"])
    if st.button("Generate Plot", type="primary"):
        with st.spinner("Developing plot ideas..."):
            try:
                st.session_state.result = generate_text(build_prompt("Create a compelling story outline with premise, main characters, inciting incident, rising action, midpoint, climax, resolution and three possible plot twists.", f"Genre: {genre}\nStarting idea: {seed}\nStructure: {plot_type}"), 0.9, 2200)
            except Exception as e: st.error(str(e))
    if st.session_state.result: st.markdown(st.session_state.result)

elif page == "Writing Assistant":
    st.title("🪄 AI Writing Assistant")
    task = st.selectbox("Choose a writing task", ["Improve my writing", "Fix grammar and clarity", "Make it more suspenseful", "Convert to first person", "Convert to third person", "Write natural dialogue", "Summarize this story", "Suggest a better title"])
    draft = st.text_area("Paste your text", height=260, placeholder="Paste your story or paragraph here...")
    if st.button("Improve with Gemini", type="primary"):
        if not draft.strip(): st.warning("Please paste some text first.")
        else:
            with st.spinner("Working on your text..."):
                try:
                    st.session_state.result = generate_text(build_prompt(task, draft), 0.65, 2500)
                except Exception as e: st.error(str(e))
    if st.session_state.result: st.markdown(st.session_state.result)

elif page == "My Library":
    st.title("📖 My Story Library")
    stories = get_stories()
    if not stories:
        st.info("Your library is empty. Generate a story and save it from Story Studio.")
    for story in stories:
        with st.expander(f"{story['title']}  ·  {story['genre'] or 'Uncategorized'}  ·  {story['created_at']}"):
            st.markdown(story['content'])
            st.download_button("Download", story['content'], file_name=f"story_{story['id']}.md", key=f"download_{story['id']}")
            if st.button("Delete", key=f"delete_{story['id']}"):
                delete_story(story['id'])
                st.rerun()

st.divider()
st.caption("StorySpinner 2.0 · Built with Python, Streamlit, SQLite and Google Gemini API")
