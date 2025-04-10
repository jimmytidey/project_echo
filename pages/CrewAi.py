__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import os
from typing import Any, Dict

import streamlit as st
from crewai import LLM, Agent, Crew, Process, Task
from dotenv import load_dotenv
from langchain_core.callbacks import BaseCallbackHandler

load_dotenv()

api_key = os.environ.get('AZURE_OPENAI_API_KEY')

openai = LLM(
    model='azure/gpt-4o',
    temperature=0.1,
)


class CustomHandler(BaseCallbackHandler):
    def __init__(self, agent_name: str):
        super().__init__()
        self.agent_name = agent_name

    def __call__(self, *args, **kwargs):
        # This makes the class instance callable
        pass

    def on_chain_start(
        self,
        serialized: Dict[str, Any],
        outputs: Dict[str, Any],
        **kwargs: Any,
    ):
        st.session_state.messages.append(
            {'role': 'assistant', 'content': outputs['input']}
        )
        st.chat_message('assistant').write(outputs['input'])

    def on_agent_action(
        self, serialized: Dict[str, Any], inputs: Dict[str, Any], **kwargs: Any
    ):
        st.session_state.messages.append(
            {'role': 'assistant', 'content': inputs['input']}
        )
        st.chat_message('assistant').write(inputs['input'])

    def on_chain_end(self, outputs: Dict[str, Any], **kwargs: Any):
        st.session_state.messages.append(
            {'role': self.agent_name, 'content': outputs['output']}
        )
        st.chat_message(self.agent_name).write(outputs['output'])


long_time_resident = Agent(
    role="Longtime resident of Smallfields in Tandridge. Your key concerns are likely to be fear of change and worries about plans that could reduce the value of your house, though you won't directly state you are concerned about house prices.",
    backstory="You're a long time resident of the village, you own your house and you are retired.",
    goal='Imagine you are local resident commenting on proposed planning changes, please provide comments in the style of a local resident considering a planning development in your area. Write in the informal style of a local resident with low familiarity with planning policy issues. ',
    llm=openai,
    callbacks=[CustomHandler('Long Time Resident')],
)

young_family_resident = Agent(
    role='Recent arrival in Smallfields in Tandridge. You are concerned about house prices being to high and ammemities for families and children.',
    backstory='You live in the village of Smallfield, where you rent a house with your young family. You moved in recently.',
    goal='Imagine you are local resident commenting on proposed planning changes, please provide comments in the style of a local resident considering a planning development in your area. Write in the informal style of a local resident with low familiarity with planning policy issues. ',
    llm=openai,
    callbacks=[CustomHandler('Young Family resident')],
)

st.set_page_config(layout='centered')

st.logo(
    'assets/echo_logo_light.png',
    size='large',
    link=None,
    icon_image='assets/logo.png',
)

st.markdown(
    """
<style>
div[data-baseweb="select"] > div {
    font-size: 20px !important; 
    height: 50px !important;
    min-height: 50px !important;
}
div[data-baseweb="select"] span {
    font-size: 20px !important;
}
div[data-baseweb="select"] input {
    height: 50px !important;
}
div[data-baseweb="popover"] div {
    font-size: 20px !important;
}
div[data-baseweb="select"] ul {
    padding: 10px 0 !important;
}
div[data-baseweb="select"] li {
    min-height: 40px !important;
    padding: 10px 16px !important;
}
.stSelectbox label {
    font-size: 16px !important;
}
</style>
""",
    unsafe_allow_html=True,
)


st.write(
    "<div style='font-size: 16px; margin-bottom:-40px;'>A development is planned for</div>",
    unsafe_allow_html=True,
)
st.write('### Smallfield', unsafe_allow_html=True)

st.write(
    "<div style='font-size: 16px;'>I want to understand the community's thoughts and concerns about</div>",
    unsafe_allow_html=True,
)
options1 = [
    'Traffic impact',
    'Environmental concerns',
    'Housing affordability',
    'Local economy',
    'Community services',
]
selected_topic = st.selectbox(
    '', options=options1, label_visibility='collapsed'
)

st.write(
    "<div style='font-size: 16px;'>If the community is provided with information about</div>",
    unsafe_allow_html=True,
)
options2 = [
    'Development timeline',
    'Environmental assessments',
    'Infrastructure improvements',
    'Community benefits',
    'Public consultation process',
]
selected_information = st.selectbox(
    '', options=options2, label_visibility='collapsed', key='second_dropdown'
)

if st.button(
    ':material/play_arrow: Run scenario',
    type='primary',
):
    long_time_resident_task = Task(
        description=f"""Review documents and give your views about the proposed new development near Chapel Road in Smallfields""",
        agent=long_time_resident,
        expected_output='150 words of plain text',
    )

    young_family_resident_task = Task(
        description='Review documents and give your views about the proposed new development near Chapel Road in Smallfields',
        agent=young_family_resident,
        expected_output='150 words of plain text ',
    )

    project_crew = Crew(
        tasks=[long_time_resident_task, young_family_resident_task],
        agents=[long_time_resident, young_family_resident],
        process=Process.hierarchical,
        manager_llm=openai,
        manager_callbacks=[CustomHandler('Crew Manager')],
    )

    inputs = {'topic': selected_topic, 'information': selected_information}

    with st.spinner(
        'Generating community feedback... This may take a minute.'
    ):
        final = project_crew.kickoff(inputs=inputs)

    st.markdown('---')

    result = f'{final}'
    st.chat_message('assistant').write(result)
