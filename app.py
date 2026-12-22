from card import generate_card
import json
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="The Tree of Wishes",
    page_icon="🎄",
    layout="centered"
)

BASE_DIR = Path(__file__).parent

# Load wishes
with (BASE_DIR / "wishes.json").open(encoding="utf-8") as file:
    wishes = json.load(file)

# Christmas colour palette
GOLD = "#D7B778"
RED = "#A83B47"
BLUE = "#355A85"
IVORY = "#F6EDD9"
ROSE = "#A76D86"
COPPER = "#B87646"
GREEN = "#528C78"

# Individual ornament colours
ornament_colors = [
    GOLD, RED,

    BLUE, ROSE, GOLD,

    RED, IVORY, GREEN, BLUE,

    COPPER, GOLD, ROSE, RED, IVORY,

    BLUE, GREEN, RED, IVORY, GOLD, COPPER,

    RED, ROSE, GOLD, BLUE, COPPER, IVORY, GREEN
]

# Load styles
css = (BASE_DIR / "style.css").read_text(
    encoding="utf-8"
)

# Assign a permanent colour to each ornament
ornament_css = ""

for wish, color in zip(wishes, ornament_colors):

    ornament_css += f"""
    .st-key-wish_tree .st-key-ornament_{wish['id']} button {{
        --ornament: {color} !important;
    }}
    """

st.markdown(
    f"<style>{css}\n{ornament_css}</style>",
    unsafe_allow_html=True
)

# Session state
if "selected_wish" not in st.session_state:
    st.session_state.selected_wish = None

# Header
st.title("The Tree of Wishes")
st.subheader("27 wishes for 2027")

st.markdown(
    '<p class="tree-instructions">'
    'Choose a Christmas bauble &nbsp; • &nbsp; '
    'Click &nbsp; • &nbsp; '
    'Enjoy my wish for you'
    '</p>',
    unsafe_allow_html=True
)

# Scroll state
scroll_requested = False

# Interactive Christmas tree
with st.container(key="wish_tree"):

    st.markdown(
        '<div class="tree-star">★</div>',
        unsafe_allow_html=True
    )

    index = 0

    for count in range(2, 8):

        padding = (7 - count) / 2

        if padding > 0:
            columns = st.columns(
                [padding] + [1] * count + [padding]
            )
            ornaments = columns[1:-1]
        else:
            ornaments = st.columns(count)

        for column in ornaments:

            wish = wishes[index]

            with column:

                if st.button(
                    f"{wish['id']:02d}",
                    key=f"ornament_{wish['id']}"
                ):

                    st.session_state.selected_wish = wish
                    scroll_requested = True

                    st.session_state.scroll_token = (
                        st.session_state.get("scroll_token", 0) + 1
                    )

            index += 1


# Reveal wish
if st.session_state.selected_wish:

    wish = st.session_state.selected_wish

    card_image = generate_card(
        wish,
        "friend",
        "Isabelly Gomes"
    )

    with st.container(key="revealed_wish"):

        st.image(
            card_image,
            width="stretch"
        )


    # Automatically scroll to the revealed wish
    if scroll_requested:

        st.html(
            f'<span hidden data-scroll="{st.session_state.scroll_token}"></span>'
            """
            <script>
                setTimeout(function() {
                    const card = document.querySelector(
                        ".st-key-revealed_wish"
                    );

                    if (card) {
                        const reduceMotion = window.matchMedia(
                            "(prefers-reduced-motion: reduce)"
                        ).matches;

                        card.scrollIntoView({
                            behavior: reduceMotion ? "auto" : "smooth",
                            block: "start"
                        });
                    }
                }, 400);
            </script>
            """,
            unsafe_allow_javascript=True
        )
# Footer
st.divider()

st.markdown(
    "**27 wishes. Countless connections.**"
)

st.caption(
    "Designed & developed by Isabelly Gomes · Exploration Lab\n\nBuilt with Python & Streamlit · [isabellygomes.com](https://isabellygomes.com)"
)