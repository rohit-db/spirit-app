"""
Spirit Airlines Custom Agent App
Main Streamlit application for the Spirit Airlines Business Intelligence Agent
"""
import asyncio
import logging
import streamlit as st
import os
from typing import Dict, Any
from dotenv import load_dotenv

# Import configuration
from config.settings import settings
from config.constants import SPIRIT_AIRLINES, CHART_COLORS
from ui.styling import apply_spirit_styling

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title=f"{SPIRIT_AIRLINES['company_name']} Business Intelligence Agent",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_spirit_styling()

# Agent context manager removed - using direct API calls instead

def initialize_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []

def render_sidebar():
    """Render ChatGPT-style minimal sidebar"""
    with st.sidebar:
        # Spirit Airlines branding with logo
        st.markdown(f"""
        <div style="
            padding: 1rem 0 2rem 0;
            text-align: center;
            border-bottom: 2px solid #000000;
            margin-bottom: 1rem;
        ">
            <img src="https://content.spirit.com/a/1679" alt="Spirit Airlines Logo" style="
                height: 32px;
                width: auto;
                margin-bottom: 0.5rem;
            ">
            <div style="
                font-size: 1.1rem; 
                font-weight: 700; 
                color: #000000; 
                margin-bottom: 0.25rem;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            ">
                Spirit Airlines
            </div>
            <div style="
                font-size: 0.75rem; 
                color: #000000; 
                font-weight: 500;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            ">
                Business Intelligence
            </div>
            <div style="
                font-size: 0.625rem; 
                color: #333333; 
                margin-top: 0.5rem;
            ">
                v{settings.app_version}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Simple status indicator
        st.markdown(f"""
        <div style="
            padding: 0.75rem 0;
            border-top: 1px solid #000000;
            margin-top: 1rem;
        ">
            <div style="
                font-size: 0.75rem;
                color: #333333;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                margin-bottom: 0.25rem;
                font-weight: 500;
            ">
                Status
            </div>
            <div style="
                font-size: 0.875rem;
                color: #000000;
                font-weight: 600;
            ">
                🟢 Connected
            </div>
        </div>
        """, unsafe_allow_html=True)

def render_header():
    """Render ultra-clean, minimal header"""
    from ui.styling import create_clean_header
    create_clean_header()

def render_chat_interface():
    """Render the clean chat interface"""
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
            # Display additional data if available
            if "data" in message and message["data"]:
                display_message_data(message["data"])
            
            # Display visualizations if available
            if "visualizations" in message and message["visualizations"]:
                display_visualizations(message["visualizations"])
    
    # Chat input
    if prompt := st.chat_input("Ask about Spirit Airlines business data..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Process with agent
        with st.chat_message("assistant"):
            with st.spinner("Analyzing your request..."):
                response = asyncio.run(process_user_query(prompt))
                
                if response.get("success"):
                    st.markdown(response.get("content", "I'm processing your request..."))
                    
                    # Store response data
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response.get("content", ""),
                        "data": response.get("data"),
                        "visualizations": response.get("visualizations")
                    })
                else:
                    st.error("Sorry, I encountered an error processing your request. Please try again.")

async def process_user_query(query: str):
    """Process user query using the actual Databricks agent"""
    try:
        from openai import OpenAI
        import os
        from dotenv import load_dotenv
        
        # Load environment variables
        load_dotenv('/Users/rohit.bhagwat/spirit-airlines-demo/.databricks/.tokens.env')
        DATABRICKS_TOKEN = os.environ.get('DATABRICKS_TOKEN')
        
        if not DATABRICKS_TOKEN:
            return {
                "success": False,
                "content": "Error: Databricks token not found. Please check your environment configuration.",
                "data": None,
                "visualizations": None
            }
        
        # Initialize OpenAI client for Databricks
        client = OpenAI(
            api_key=DATABRICKS_TOKEN,
            base_url="https://adb-984752964297111.11.azuredatabricks.net/serving-endpoints"
        )
        
        # Call the agent
        response = client.responses.create(
            model="mas-1a0aee60-endpoint",
            input=[
                {
                    "role": "user",
                    "content": query
                }
            ]
        )
        
        # Extract the response text
        if response.output and len(response.output) > 0:
            output_message = response.output[0]
            if hasattr(output_message, 'content') and output_message.content:
                content = output_message.content[0]
                if hasattr(content, 'text'):
                    response_text = content.text
                else:
                    response_text = str(content)
            else:
                response_text = "I received a response but couldn't extract the text content."
        else:
            response_text = "I didn't receive a valid response from the agent."
        
        return {
            "success": True,
            "content": response_text,
            "data": None,
            "visualizations": None
        }
        
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        return {
            "success": False,
            "content": f"Sorry, I encountered an error while processing your request: {str(e)}",
            "data": None,
            "visualizations": None
        }

def display_message_data(data: Dict[str, Any]):
    """Display message data in a clean format"""
    if data:
        st.json(data)

def display_visualizations(visualizations: list):
    """Display visualizations"""
    if visualizations:
        for viz in visualizations:
            if viz.get("type") == "chart":
                st.plotly_chart(viz.get("figure"), use_container_width=True)
            elif viz.get("type") == "table":
                st.dataframe(viz.get("data"), use_container_width=True)

# Export functionality removed for minimal demo

def main():
    """Main application function"""
    initialize_session_state()
    
    # Render sidebar
    render_sidebar()
    
    # Render clean header
    render_header()
    
    # Render chat interface
    render_chat_interface()

if __name__ == "__main__":
    main()
