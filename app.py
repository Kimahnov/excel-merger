# =============================================================================
# EXCEL MERGER - MVP
# Streamlit app to merge multiple Excel files into one
# =============================================================================

import streamlit as st
import pandas as pd
from io import BytesIO

# -----------------------------------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Excel Merger",
    page_icon="📊",
    layout="centered"
)

# -----------------------------------------------------------------------------
# CUSTOM CSS
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    /* General style */
    .main {
        padding-top: 2rem;
    }
    
    /* Main title */
    .title {
        text-align: center;
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A5F;
        margin-bottom: 0.5rem;
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    
    /* Success box */
    .success-box {
        background-color: #D4EDDA;
        border: 1px solid #C3E6CB;
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        margin: 1rem 0;
    }
    
    /* Instructions */
    .instructions {
        background-color: #F8F9FA;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #999;
        font-size: 0.85rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #eee;
    }
    
    /* Hide Streamlit menu */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# HEADER
# -----------------------------------------------------------------------------
st.markdown('<p class="title">📊 Excel Merger</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Merge multiple Excel files in 30 seconds</p>', unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# INSTRUCTIONS
# -----------------------------------------------------------------------------
with st.expander("ℹ️ How does it work?", expanded=False):
    st.markdown("""
    **3 simple steps:**
    1. 📂 **Drop your files** Excel (.xlsx or .xls)
    2. ▶️ **Click Merge**
    3. ⬇️ **Download** your merged file
    
    **Notes:**
    - Files must have the same structure (same columns)
    - The merged file keeps all rows from all files
    - Headers are automatically detected
    """)

# -----------------------------------------------------------------------------
# UPLOAD ZONE
# -----------------------------------------------------------------------------
st.markdown("### 📂 Step 1: Drop your files")

uploaded_files = st.file_uploader(
    "Drag your Excel files here",
    type=["xlsx", "xls"],
    accept_multiple_files=True,
    help="You can select multiple files at once"
)

# -----------------------------------------------------------------------------
# FILE PROCESSING
# -----------------------------------------------------------------------------
if uploaded_files:
    st.markdown(f"**{len(uploaded_files)} file(s) selected**")
    
    # Show file list
    for i, file in enumerate(uploaded_files, 1):
        st.text(f"  {i}. {file.name}")
    
    st.markdown("---")
    st.markdown("### ▶️ Step 2: Merge")
    
    # Merge button
    if st.button("🔗 Merge files", type="primary", use_container_width=True):
        
        try:
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            all_dataframes = []
            
            # Read each file
            for i, file in enumerate(uploaded_files):
                status_text.text(f"📖 Reading {file.name}...")
                
                # Read Excel file
                df = pd.read_excel(file)
                all_dataframes.append(df)
                
                # Update progress
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            status_text.text("🔗 Merging...")
            
            # Merge all DataFrames
            merged_df = pd.concat(all_dataframes, ignore_index=True)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Show success
            st.success(f"✅ Merge complete! {len(merged_df)} rows total")
            
            # Preview result
            st.markdown("### 👀 Result preview")
            st.dataframe(merged_df.head(10), use_container_width=True)
            
            if len(merged_df) > 10:
                st.caption(f"Showing first 10 rows out of {len(merged_df)}")
            
            # Stats
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(merged_df))
            with col2:
                st.metric("Columns", len(merged_df.columns))
            with col3:
                st.metric("Files", len(uploaded_files))
            
            st.markdown("---")
            st.markdown("### ⬇️ Step 3: Download")
            
            # Prepare download file
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                merged_df.to_excel(writer, index=False, sheet_name='Merged data')
            output.seek(0)
            
            # Download button
            st.download_button(
                label="⬇️ Download merged file",
                data=output,
                file_name="merged_file.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                type="primary",
                use_container_width=True
            )
            
        except Exception as e:
            st.error(f"❌ Error during merge: {str(e)}")
            st.info("💡 Make sure your files have the same structure (same columns)")

else:
    # Waiting message
    st.info("👆 Start by dropping your Excel files above")

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.markdown("---")
st.markdown("""
<div class="footer">
    <p>Made with ❤️ to save you time</p>
    <p>Like this tool? <a href="#">Share it!</a></p>
</div>
""", unsafe_allow_html=True)
