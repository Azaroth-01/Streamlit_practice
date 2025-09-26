import streamlit as st

st.title("this is the landing page")
st.write("click to go to next page")


st.navigation([
    st.Page('landing.py', title="homePage", icon="🏠"),
    st.Page('pages/chapter-one.py', title="page1", url_path="page1", icon="📊"),
    st.Page('pages/chapter-two.py',title='page2',url_path='chai')
])


if st.button("Go to Page 2"):
    st.switch_page("pages"
    "/chapter-two.py")

    # In landing.py


# Function to be called when the widget's value changes
def save_value(widget_key):
    # Copy the value from the temporary widget key to a permanent key
    st.session_state[widget_key] = st.session_state[f"_{widget_key}"]

# Check if the session state key exists. If not, initialize it.
if 'my_slider_value' not in st.session_state:
    st.session_state['my_slider_value'] = 50

# The widget's value is initially set from the session state.
# The `on_change` argument calls the `save_value` function.
st.slider(
    "Select a value",
    min_value=0,
    max_value=100,
    key='_my_slider_value',  # Use a temporary key for the widget
    value=st.session_state['my_slider_value'],
    on_change=save_value,
    args=('my_slider_value',) # Pass the permanent key as an argument
)

st.write(f"The current slider value is: {st.session_state['my_slider_value']}")


if 'button' not in st.session_state:
    st.session_state.button=False


def click_button():
    st.session_state.button=not st.session_state.button
    
label="on" if st.session_state.button else "off"


st.button(label, on_click=click_button)

if st.session_state.button:
    st.write("button is on")
    st.slider("select a value",0,10,5)
else:
    st.write("button off")


def display_input_row(index):
    left, middle, right = st.columns(3)
    left.text_input('First', key=f'first_{index}')
    middle.text_input('Middle', key=f'middle_{index}')
    right.text_input('Last', key=f'last_{index}')

if 'rows' not in st.session_state:
    st.session_state['rows'] = 0

def increase_rows():
    st.session_state['rows'] += 1

st.button('Add person', on_click=increase_rows)

for i in range(st.session_state['rows']):
    display_input_row(i)

# Show the results
st.subheader('People')
for i in range(st.session_state['rows']):
    st.write(
        f'Person {i+1}:',
        st.session_state[f'first_{i}'],
        st.session_state[f'middle_{i}'],
        st.session_state[f'last_{i}']
    )