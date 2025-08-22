
import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="AI Resume Critiquire ",page_icon="BOOK",layout="centered")
st.title("AI Resume critiquire")
st.markdown("upload ur resume  and get ai -powered  feedback tailored to your needs!")

OpenAI_API_KEY=os.getenv("you_api_key")
upload_resume=st.file_uploader("upload your resume (pdf or txt)",type=['pdf','txt'])
job_role=st.text_input("enter the job role you're targetting")
analyze=st.button("analyze reume")

def extract_from_pdf(pdf_file):
    pdf_reader=PyPDF2.PdfReader(pdf_file)
    text=""
    for page in pdf_reader.pages:
        text+=page.extract_text()+"\n"
    return text
def extract_text_from_file(uploaded_file):
    if uploaded_file.type== "application/pdf":
        return extract_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")
if analyze and upload_resume:
    try:
        file_content=extract_text_from_file(upload_resume)
        if not file_content.strip():
            st.error("file does not have any content ....")
            st.stop()
        prompt = f"""
                        Please analyze this resume and provide constructive feedback.

                        Focus on the following aspects:
                        1. Content clarity and impact
                        2. Skills presentation
                        3. Experience descriptions
                        4. Specific improvements for {job_role if job_role else 'general job applications'}

                        Resume content:
                        {file_content}

                        Please provide your analysis in a clear, structured format with specific recommendations.
                        """    
        client=OpenAI(api_key="your_api-key")
        response=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system","content":"you are an expert reviewer with year of experience in HR and recruitment. "},
                {
                    "role":"user","content":prompt
                }
            ],
            temperature=0.7,
            max_tokens=800
        )
        st.markdown("### Analysis Result")
        st.markdown(response.choices[0].message.content)
    except Exception as e:
        st.error("an error occured: ",str(e))