import json

import streamlit as st


def stream_data(response):
    for word in response.split():
        yield word + ' '
        # time.sleep(0.04)


def generate_agent_responses(conversation):
    responses = []
    for message in conversation:
        response_text = f"{message['role']}: {message['content']}"
        responses.append({'role': 'assistant', 'content': response_text})

    return responses


st.set_page_config(layout='wide')

st.logo(
    'assets/echo_logo_light.png',
    size='large',
    link=None,
    icon_image='assets/logo.png',
)

st.markdown(
    """
    <style>  

    div[data-testid="stHorizontalBlock"] > div {
        background-color: #F0F2F6;
        padding: 20px;
        border-radius: 10px;
    }

    textarea {
        background-color: #fff !important;
    }    

    [data-testid="stFileUploaderDropzone"] {
        background-color: #fff !important;
        padding: 10px !important;
        border-radius: 8px !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

data = {}
with open('data.json') as json_data:
    data = json.load(json_data)
    json_data.close()

if 'scenarios' not in st.session_state:
    st.session_state.scenarios = data.get('scenarios', [])

if 'selected_scenario' not in st.session_state:
    st.session_state.selected_scenario = st.session_state.scenarios[0]

st.sidebar.title('Scenarios')

for i, scenario in enumerate(st.session_state.scenarios):
    if isinstance(scenario, str):
        scenario = {
            'id': str(i),
            'name': scenario,
            'representatives': [],
            'questions': [],
            'result': [],
        }
        st.session_state.scenarios[i] = scenario

    if st.sidebar.button(scenario['name'], use_container_width=True):
        st.session_state.selected_scenario = scenario
        st.rerun()

if st.sidebar.button(
    ':material/add_circle: New scenario', use_container_width=True
):
    new_scenario_name = f'Scenario {len(st.session_state.scenarios) + 1}'
    new_scenario = {
        'id': str(len(st.session_state.scenarios) + 1),
        'name': new_scenario_name,
        'representatives': [],
        'questions': [],
        'result': [],
    }
    st.session_state.scenarios.append(new_scenario)
    st.session_state.selected_scenario = new_scenario
    st.rerun()

st.title(st.session_state.selected_scenario['name'])
tabs = st.tabs(['Scenario design', 'Results'])

with tabs[0]:
    col1, col2, col3 = st.columns([1.1, 1.1, 1])

    with col1:
        st.subheader('Community representative')
        st.caption(
            'Describe the type of community member you would like to hear from'
        )

        if (
            'representatives' not in st.session_state
            or 'prev_scenario_id_rep' not in st.session_state
            or st.session_state.prev_scenario_id_rep
            != st.session_state.selected_scenario.get('id', '')
        ):
            st.session_state.representatives = []
            st.session_state.prev_scenario_id_rep = (
                st.session_state.selected_scenario.get('id', '')
            )

            if st.session_state.selected_scenario.get('representatives'):
                for rep in st.session_state.selected_scenario[
                    'representatives'
                ]:
                    st.session_state.representatives.append(rep['backstory'])

            if not st.session_state.representatives:
                st.session_state.representatives.append('')

        for i, representative in enumerate(st.session_state.representatives):
            st.session_state.representatives[i] = st.text_area(
                f'Representative {i+1}', representative, key=f'rep_{i}'
            )

        if st.button(
            ':material/add_circle: Add another representative',
            use_container_width=True,
        ):
            st.session_state.representatives.append('')

            if 'representatives' not in st.session_state.selected_scenario:
                st.session_state.selected_scenario['representatives'] = []

            st.session_state.selected_scenario['representatives'] = [
                {'backstory': rep} for rep in st.session_state.representatives
            ]

            st.rerun()

    with col2:
        st.subheader('Document selection')
        st.caption(
            'Select the documents you would like the scenario to take into account'
        )

        if 'uploaded_docs' not in st.session_state:
            st.session_state.uploaded_docs = []

        uploaded_files = st.file_uploader(
            'Upload documents', accept_multiple_files=True
        )

    with col3:
        st.subheader('Questions')
        st.caption(
            'Select the questions that you would like the scenario to ask'
        )

        if (
            'questions' not in st.session_state
            or 'prev_scenario_id' not in st.session_state
            or st.session_state.prev_scenario_id
            != st.session_state.selected_scenario.get('id', '')
        ):
            st.session_state.questions = []
            st.session_state.prev_scenario_id = (
                st.session_state.selected_scenario.get('id', '')
            )

            if st.session_state.selected_scenario.get('questions'):
                for q in st.session_state.selected_scenario['questions']:
                    st.session_state.questions.append(q['question'])

            if not st.session_state.questions:
                st.session_state.questions.append('')

        for i, question in enumerate(st.session_state.questions):
            st.session_state.questions[i] = st.text_area(
                f'Question {i+1}', question, key=f'question_{i}'
            )

        if st.button(
            ':material/add_circle: Add another question',
            use_container_width=True,
        ):
            st.session_state.questions.append('')

            if 'questions' not in st.session_state.selected_scenario:
                st.session_state.selected_scenario['questions'] = []

            st.session_state.selected_scenario['questions'] = [
                {'question': q} for q in st.session_state.questions
            ]
            st.rerun()

    st.markdown('---')
    if st.button(
        ':material/play_arrow: Run scenario',
        type='primary',
    ):
        st.success('Scenario executed! (mock)')

with tabs[1]:
    current_scenario_id = st.session_state.selected_scenario.get('id', '')

    if (
        'result_scenario_id' not in st.session_state
        or st.session_state.result_scenario_id != current_scenario_id
    ):
        st.session_state.result = []
        st.session_state.results_generated = False
        st.session_state.result_scenario_id = current_scenario_id

    if not st.session_state.get('results_generated', False):
        if st.session_state.selected_scenario.get('result'):
            agent_responses = generate_agent_responses(
                st.session_state.selected_scenario['result']
            )

            st.session_state.result = agent_responses
            st.session_state.results_generated = True

            for response in agent_responses:
                with st.chat_message('assistant'):
                    st.write_stream(stream_data(response['content']))
        else:
            st.session_state.result = []
            st.session_state.results_generated = True
            st.warning('No results available for this scenario yet.')
    else:
        if st.session_state.result:
            for response in st.session_state.result:
                with st.chat_message('assistant'):
                    st.write(response['content'])
        else:
            st.warning('No results available for this scenario yet.')
