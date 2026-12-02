import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_INTERVIEW_ASSISTANT")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by REYA")
role=st.selectbox("Job role",
["Python developer","Java developer","Data Analyst","Full stack developer"]) 
key = st.secrets("qroq_api_key")
client=Groq(api_key=key)
prompt="Generate 5 interview questions for the role of" + role
if st.button("Generate response"):
  response=client.chat.completions.create(
  model="openai-gpt-oss-120b",
  messages=[{"role":"system","content":"You are a 10 years experienced technical interviewer"},
            {"role":"user","content":prompt}],temperature=0.7)
  output = response.choices[0].message.content
  st.write(output)
