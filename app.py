"""
Streamlit UI for Urdu Poetry Behr Analyzer
"""

import streamlit as st
import pandas as pd
from behr_analyzer import BehrAnalyzer, AnalysisResult

# Page configuration
st.set_page_config(
    page_title="Urdu Poetry Behr Analyzer",
    page_icon="📜",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #2E4057;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .subtitle {
        text-align: center;
        color: #5C677D;
        font-size: 1.2em;
        margin-bottom: 30px;
    }
    .syllable-box {
        display: inline-block;
        padding: 5px 10px;
        margin: 2px;
        border: 1px solid #ddd;
        border-radius: 5px;
        background-color: #f8f9fa;
        text-align: center;
        min-width: 40px;
    }
    .weight-box {
        display: inline-block;
        padding: 3px 8px;
        margin: 2px;
        border-radius: 3px;
        background-color: #e7f3ff;
        text-align: center;
        min-width: 40px;
        font-weight: bold;
    }
    .error-syllable {
        background-color: #ffebee !important;
        border-color: #ef5350 !important;
    }
    .arkaan-box {
        display: inline-block;
        padding: 8px 15px;
        margin: 5px;
        border: 2px solid #4CAF50;
        border-radius: 8px;
        background-color: #e8f5e9;
        font-family: monospace;
        font-size: 0.9em;
    }
    .behr-name {
        color: #1976D2;
        font-size: 1.3em;
        font-weight: bold;
        margin: 15px 0;
    }
    .info-box {
        padding: 15px;
        border-radius: 8px;
        background-color: #fff3e0;
        border-left: 4px solid #ff9800;
        margin: 10px 0;
    }
    .success-box {
        padding: 15px;
        border-radius: 8px;
        background-color: #e8f5e9;
        border-left: 4px solid #4caf50;
        margin: 10px 0;
    }
    .error-box {
        padding: 15px;
        border-radius: 8px;
        background-color: #ffebee;
        border-left: 4px solid #f44336;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

def render_syllable_visualization(result: AnalysisResult, line_number: int):
    """Render syllable visualization with weights"""
    st.markdown(f"### Line {line_number}")
    
    # Original text
    st.markdown(f"**Original Text:** {result.line}")
    
    # Syllables with highlighting for errors
    error_positions = {err[0] for err in result.errors if err[0] >= 0}
    
    st.markdown("**Syllables:**")
    syllable_html = ""
    for i, syl in enumerate(result.syllables):
        error_class = "error-syllable" if i in error_positions else ""
        syllable_html += f'<div class="syllable-box {error_class}">{syl}</div>'
    st.markdown(syllable_html, unsafe_allow_html=True)
    
    # Weights (Vazn)
    st.markdown("**Vazn (Weights):**")
    weight_html = ""
    for i, weight in enumerate(result.weights):
        error_class = "error-syllable" if i in error_positions else ""
        weight_html += f'<div class="weight-box {error_class}">{weight}</div>'
    st.markdown(weight_html, unsafe_allow_html=True)
    
    # Pattern as string
    pattern_str = " ".join(map(str, result.weights))
    st.markdown(f"**Pattern:** `{pattern_str}`")
    

def render_behr_info(result: AnalysisResult):
    """Render Behr identification information"""
    if result.matched_behr:
        st.markdown(f'<div class="success-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="behr-name">✓ Perfect Match: {result.matched_behr.name}</div>', 
                   unsafe_allow_html=True)
        
        # Show arkaan breakdown
        st.markdown("**Arkaan (Metrical Feet):**")
        arkaan_html = ""
        for i, arkaan_name in enumerate(result.matched_behr.arkaan_pattern):
            weights = " ".join(map(str, result.matched_behr.arkaan_weights[i]))
            arkaan_html += f'<div class="arkaan-box">{arkaan_name}<br/>{weights}</div>'
        st.markdown(arkaan_html, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    elif result.closest_behr:
        st.markdown(f'<div class="info-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="behr-name">⚠ Closest Match: {result.closest_behr.name}</div>', 
                   unsafe_allow_html=True)
        st.markdown(f"**Similarity:** {result.similarity_score:.1%}")
        
        # Show expected pattern
        expected_pattern = " ".join(map(str, result.closest_behr.weight_pattern))
        actual_pattern = " ".join(map(str, result.weights))
        
        st.markdown("**Expected Pattern:**")
        st.code(expected_pattern)
        st.markdown("**Actual Pattern:**")
        st.code(actual_pattern)
        
        # Show arkaan breakdown
        st.markdown("**Expected Arkaan:**")
        arkaan_html = ""
        for i, arkaan_name in enumerate(result.closest_behr.arkaan_pattern):
            weights = " ".join(map(str, result.closest_behr.arkaan_weights[i]))
            arkaan_html += f'<div class="arkaan-box">{arkaan_name}<br/>{weights}</div>'
        st.markdown(arkaan_html, unsafe_allow_html=True)
        
        # Show errors
        if result.errors:
            st.markdown("**Errors Detected:**")
            for error in result.errors:
                if error[0] >= 0:
                    st.markdown(f"- Position {error[0] + 1}: {error[1]}")
                else:
                    st.markdown(f"- {error[1]}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="error-box">', unsafe_allow_html=True)
        st.markdown("**❌ No matching Behr found**")
        st.markdown("The input does not closely match any known Behr pattern.")
        st.markdown('</div>', unsafe_allow_html=True)


def render_comparison_table(result1: AnalysisResult, result2: AnalysisResult):
    """Render comparison table for both lines"""
    st.markdown("### Comparison")
    
    data = {
        "": ["Line 1", "Line 2"],
        "Pattern": [
            " ".join(map(str, result1.weights)),
            " ".join(map(str, result2.weights))
        ],
        "Syllable Count": [len(result1.syllables), len(result2.syllables)],
        "Matched Behr": [
            result1.matched_behr.name if result1.matched_behr else "None",
            result2.matched_behr.name if result2.matched_behr else "None"
        ],
        "Closest Behr": [
            result1.closest_behr.name if result1.closest_behr else "None",
            result2.closest_behr.name if result2.closest_behr else "None"
        ],
        "Similarity": [
            f"{result1.similarity_score:.1%}",
            f"{result2.similarity_score:.1%}"
        ]
    }
    
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Check if both lines match the same Behr
    if result1.matched_behr and result2.matched_behr:
        if result1.matched_behr.name == result2.matched_behr.name:
            st.success(f"✓ Both lines perfectly match **{result1.matched_behr.name}**")
        else:
            st.warning("⚠ Lines match different Behrs - this is not a valid couplet!")
    elif result1.closest_behr and result2.closest_behr:
        if result1.closest_behr.name == result2.closest_behr.name:
            avg_similarity = (result1.similarity_score + result2.similarity_score) / 2
            st.info(f"Both lines closest to **{result1.closest_behr.name}** (Average similarity: {avg_similarity:.1%})")
        else:
            st.warning("⚠ Lines match different Behrs - this is not a valid couplet!")


def main():
    """Main application"""
    # Title
    st.markdown('<div class="main-title">🌙 Urdu Poetry Behr Analyzer 🌙</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Analyze the metrical pattern (Behr) of your Urdu couplets</div>', 
               unsafe_allow_html=True)
    
    # Initialize analyzer
    if 'analyzer' not in st.session_state:
        with st.spinner("Loading Behr database..."):
            st.session_state.analyzer = BehrAnalyzer()
    
    analyzer = st.session_state.analyzer
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.write("""
        This tool analyzes Urdu poetry written in Devanagari script to identify its **Behr** (meter).
        
        **How to use:**
        1. Enter both lines of your couplet (Sher) in Devanagari
        2. Click "Analyze Couplet"
        3. View the syllable breakdown and Behr identification
        
        **Features:**
        - Automatic Devanagari to ISO transliteration
        - Syllable weight calculation (1 = light, 2 = heavy)
        - Behr pattern matching
        - Error detection and highlighting
        - Arkaan (metrical feet) visualization
        """)
        
        st.header("📚 Common Behrs")
        st.write("""
        - **Hazaj**: Based on mafā'īlun (1-2-2-2)
        - **Ramal**: Based on fā'ilātun (2-1-2-2)
        - **Mutaqaarib**: Based on fa'ūlun (1-2-2)
        - **Mutadaarik**: Based on fā'ilun (2-1-2)
        - **Kaamil**: Based on mutafā'ilun (1-1-2-1-2)
        - **Rajaz**: Based on mustaf'ilun (2-2-1-2)
        """)
        
        st.header("💡 Example")
        st.code("दिल ही तो है न संग ओ ख़िश्त")
        st.code("दर्द से भर न आए क्यूं")
    
    # Main input area
    st.markdown("---")
    st.header("📝 Enter Your Couplet (Devanagari)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        line1 = st.text_input("**First Line (Misra-e-Uula):**", 
                             placeholder="e.g., दिल ही तो है न संग ओ ख़िश्त")
    
    with col2:
        line2 = st.text_input("**Second Line (Misra-e-Sani):**",
                             placeholder="e.g., दर्द से भर न आए क्यूं")
    
    # Analyze button
    if st.button("🔍 Analyze Couplet", type="primary", use_container_width=True):
        if line1.strip() and line2.strip():
            with st.spinner("Analyzing..."):
                result1, result2 = analyzer.analyze_couplet(line1, line2)
            
            # Display results
            st.markdown("---")
            st.header("📊 Analysis Results")
            
            # Line 1 analysis
            col1, col2 = st.columns(2)
            
            with col1:
                render_syllable_visualization(result1, 1)
            
            with col2:
                render_syllable_visualization(result2, 2)
            
            st.markdown("---")
            
            # Behr identification
            st.header("🎯 Behr Identification")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Line 1")
                render_behr_info(result1)
            
            with col2:
                st.markdown("#### Line 2")
                render_behr_info(result2)
            
            st.markdown("---")
            
            # Comparison
            render_comparison_table(result1, result2)
            
        else:
            st.warning("⚠️ Please enter both lines of the couplet.")
    
    # Example button
    if st.button("📖 Load Example Couplet"):
        st.session_state.example_line1 = "आह को चाहिए इक उम्र असर होते तक"
        st.session_state.example_line2 = "कौन जीता है तेरी ज़ुल्फ़ के सर होने तक"
        st.rerun()
    
    # Load example if requested
    if 'example_line1' in st.session_state:
        line1 = st.session_state.example_line1
        line2 = st.session_state.example_line2
        del st.session_state.example_line1
        del st.session_state.example_line2


if __name__ == "__main__":
    main()
