import streamlit as st
import google.generativeai as genai

# Setup
genai.configure(api_key="AIzaSyBpxsY8e8n5-1EC6mOuwKWmZ52KGKhPOQw")
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("🚀 Idea Validator AI")
st.subheader("Turn your idea into a data-backed business plan.")

idea = st.text_area("Describe your idea in detail:")

if st.button("Analyze My Idea"):
    if idea:
        with st.spinner("Analyzing market data..."):
            prompt = f"""
            Act as a venture capitalist and market researcher. 
            Analyze the following business idea: "{idea}"
            Provide a detailed report in Markdown format with these sections:
            1. **Uniqueness Score (1-10)**: How different is this from existing solutions?
            2. **Success Rate**: Estimated probability of success based on current 2026 market trends.
            3. **Competitors**: List 3 similar ideas or companies already doing this.
            4. **Profit Potential**: Estimate average profit margins and revenue streams.
            5. **Improvements**: 3 specific ways to make this idea better.
            6. **Execution Risk**: What is the biggest reason this might fail?
            """
            response = model.generate_content(prompt)
            st.markdown(response.text)
    else:
        st.warning("Please enter an idea first!")
