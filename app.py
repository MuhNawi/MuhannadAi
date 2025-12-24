import streamlit as st
import os

from google import genai 

print("google-genai مثبتة بنجاح!")
# ---------------------------

# ---------------------------ة
# ---------------------------
st.set_page_config(
    page_title="Prompt Architect AI (Gemini)",
    layout="wide",
    page_icon="🏗️"
)

# ---------------------------
# ---------------------------
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
  
    st.error("⚠️ API Key غير موجود. الرجاء وضع GEMINI_API_KEY في متغيرات البيئة أو قسم Secrets.")
    st.stop()


client = genai.Client(api_key=api_key)


# ---------------------------
st.title("🏗️ Prompt Architect (Gemini Powered)")
st.markdown("Transform your idea into a high-precision prompt using Gemini 2.5 Flash and the 26 principles.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Your Inputs")
    user_idea = st.text_area(
        "Core Idea",
        placeholder="Example: Daily study schedule for AI specialization...",
        height=150
    )
    audience = st.text_input(
        "Target Audience",
        placeholder="Example: Beginners, Developers, General Public..."
    )
    example = st.text_area(
        "Few-Shot Example (Optional)",
        placeholder="If none, leave empty or type: Not Provided",
        height=100
    )
    generate_btn = st.button("Generate Prompt 🚀", type="primary", use_container_width=True)

# ---------------------------
# ---------------------------
if generate_btn:
    if not user_idea.strip():
        st.warning("⚠️ Please enter the core idea.")
    else:
        try:
          
            system_instruction = "You are a Lead Prompt Architect. Follow the 26 principles to generate a professional prompt. Output must be in English."

            normalized_example = example.strip() if example else ""
            example_value = normalized_example if normalized_example else "Not Provided"

            user_message_content = f"""
Task: Architect a professional, high-precision prompt based on these inputs:

- Idea: {user_idea}
- Target Audience: {audience if audience else "Not Provided"}
- Example: {example_value}

You MUST:
- Apply the 26 principles described in the system instruction.
- Respect the Auto-Delete Protocol for the # Few-Shot Examples section:
  - If Example is exactly "Not Provided", you MUST COMPLETELY DELETE the line containing the 'Few-Shot Examples' tag.
  - Do NOT replace it with any alternative text.
- Output the final engineered prompt in English inside a Markdown code block.
"""
            
            with col2:
                st.subheader("2. Generated Prompt")
                with st.spinner("Generating high-precision prompt..."):
                    
                  
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=user_message_content,
                        config={"system_instruction": system_instruction} 
                    )

                    final_prompt = response.text if hasattr(response, "text") else str(response)
                    st.code(final_prompt, language="markdown")
                    st.success("Prompt generated successfully! Copy the code above and use it with any model.")

        except Exception as e:
            # عرض رسالة الخطأ للمستخدم
            st.error(f"Error in connection or configuration: {e}")
