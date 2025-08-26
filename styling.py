"""
Ultra-clean, minimal professional styling for Spirit Airlines app
"""
import streamlit as st
from typing import Optional
from config.constants import CHART_COLORS

def apply_spirit_styling():
    """Apply ultra-clean, minimal professional styling"""
    
    # Ultra-clean, minimal CSS
    st.markdown(f"""
    <style>
        /* Spirit Airlines Yellow & Black Theme */
        :root {{
            --spirit-yellow: {CHART_COLORS['primary']};
            --spirit-black: #000000;
            --spirit-dark-gray: #1a1a1a;
            --spirit-gray: #666666;
            --spirit-light-gray: #f8f9fa;
            --spirit-border: #e5e7eb;
            --spirit-white: #ffffff;
        }}
        
        /* Hide Streamlit branding and clean up */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}
        
        /* Global override for any white borders */
        * {{
            border-color: transparent !important;
        }}
        
        /* Specifically target any white borders on inputs */
        input, textarea, div[data-baseweb="base-input"], div[data-baseweb="input"] {{
            border-color: transparent !important;
            outline-color: transparent !important;
        }}
        
        /* Global clean styling */
        .main .block-container {{
            padding: 1rem 2rem;
            max-width: none;
        }}
        
        /* Spirit Airlines yellow sidebar */
        .css-1d391kg {{
            background: var(--spirit-yellow);
            border-right: 3px solid var(--spirit-black);
            padding: 1rem;
            width: 260px !important;
        }}
        
        /* Hide all sidebar elements we don't want */
        .css-1d391kg h1, 
        .css-1d391kg h2, 
        .css-1d391kg h3,
        .css-1d391kg .stButton,
        .css-1d391kg .stSelectbox {{
            display: none !important;
        }}
        
        /* Spirit sidebar typography - black text on yellow */
        .css-1d391kg p, .css-1d391kg div {{
            color: var(--spirit-black) !important;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        }}
        
        /* Ultra-clean chat interface */
        .stChatMessage {{
            background: transparent;
            border: none;
            margin: 1rem 0;
            padding: 0;
            box-shadow: none;
        }}
        
        .stChatMessage[data-testid="chat-message-user"] {{
            background: var(--spirit-blue);
            color: var(--spirit-white);
            border-radius: 18px;
            padding: 0.75rem 1rem;
            margin-left: 20%;
        }}
        
        .stChatMessage[data-testid="chat-message-assistant"] {{
            background: var(--spirit-light-gray);
            color: var(--spirit-dark);
            border-radius: 18px;
            padding: 0.75rem 1rem;
            margin-right: 20%;
            border: 1px solid var(--spirit-border);
        }}
        
        /* Aggressive chat input styling - override all Streamlit defaults */
        .stChatInput,
        .stChatInput *,
        .stChatInput > div,
        .stChatInput > div > div,
        .stChatInput input,
        .stChatInput textarea {{
            border: none !important;
            outline: none !important;
            box-shadow: none !important;
            background: transparent !important;
        }}
        
        /* Target the main container specifically */
        .stChatInput > div {{
            border: 1px solid var(--spirit-border) !important;
            border-radius: 24px !important;
            background: var(--spirit-white) !important;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1) !important;
            overflow: hidden !important;
            position: relative !important;
        }}
        
        /* Target the input field */
        .stChatInput input,
        .stChatInput textarea {{
            border: none !important;
            padding: 0.75rem 1rem !important;
            font-size: 0.95rem !important;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
            background: transparent !important;
            outline: none !important;
            box-shadow: none !important;
        }}
        
        /* Remove focus states */
        .stChatInput input:focus,
        .stChatInput textarea:focus {{
            outline: none !important;
            box-shadow: none !important;
            border: none !important;
        }}
        
        /* Target any remaining Streamlit elements */
        .stChatInput [data-baseweb="base-input"],
        .stChatInput [data-baseweb="input"],
        .stChatInput [data-testid="stChatInput"] {{
            border: none !important;
            outline: none !important;
            box-shadow: none !important;
        }}
        
        /* Clean selectbox */
        .stSelectbox > div > div {{
            background: var(--spirit-white);
            border: 1px solid var(--spirit-border);
            border-radius: 6px;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }}
        
        /* Minimal dividers */
        hr {{
            border: none;
            height: 1px;
            background: var(--spirit-border);
            margin: 1rem 0;
        }}
        
        /* Hide Streamlit elements */
        .stDeployButton {{
            display: none;
        }}
        
        /* Dark mode support - clean and simple */
        @media (prefers-color-scheme: dark) {{
            .stChatInput > div {{
                background-color: #374151 !important;
                border-color: #4b5563 !important;
            }}
            
            .stChatInput input {{
                background-color: transparent !important;
                color: white !important;
            }}
            
            .stChatMessage[data-testid="chat-message-assistant"] {{
                background-color: #374151 !important;
                color: white !important;
                border-color: #4b5563 !important;
            }}
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .main .block-container {{
                padding: 1rem;
            }}
        }}
    </style>
    """, unsafe_allow_html=True)

def create_clean_header():
    """Create a Spirit Airlines themed header"""
    st.markdown(f"""
    <div style="
        text-align: center;
        padding: 1.5rem 0 2rem 0;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, {CHART_COLORS['primary']} 0%, #e6c200 100%);
        border-radius: 0 0 12px 12px;
        border-bottom: 3px solid #000000;
    ">
        <div style="
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 0.5rem;
        ">
            <img src="https://content.spirit.com/a/1679" alt="Spirit Airlines Logo" style="
                height: 40px;
                width: auto;
            ">
            <h1 style="
                margin: 0;
                color: #000000;
                font-size: 1.875rem;
                font-weight: 700;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            ">
                Spirit Airlines
            </h1>
        </div>
        <p style="
            margin: 0;
            color: #000000;
            font-size: 0.875rem;
            font-weight: 500;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        ">
            Business Intelligence Agent
        </p>
    </div>
    """, unsafe_allow_html=True)

def create_spirit_header(title: str, subtitle: Optional[str] = None):
    """Legacy function - use create_clean_header instead"""
    create_clean_header()

def apply_chart_styling(fig):
    """Apply minimal, clean styling to charts"""
    fig.update_layout(
        font=dict(
            family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
            size=12,
            color="#374151"
        ),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        title=dict(
            font=dict(
                color="#1f2937",
                size=16,
                family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
            )
        ),
        colorway=[
            CHART_COLORS['primary'],
            CHART_COLORS['secondary'],
            CHART_COLORS['accent'],
            "#10b981",
            "#ef4444",
            "#8b5cf6"
        ]
    )
    
    fig.update_xaxes(
        gridcolor="#f3f4f6",
        linecolor="#e5e7eb",
        zerolinecolor="#e5e7eb"
    )
    fig.update_yaxes(
        gridcolor="#f3f4f6",
        linecolor="#e5e7eb",
        zerolinecolor="#e5e7eb"
    )
    
    return fig