import io
import streamlit as st
import pandas as pd
from engine import inspect, matches, safe_cell
st.set_page_config(page_title='LexReview',layout='wide')
st.title('LexReview | Document Review Assistant')
st.caption('Educational prototype • Local processing • Human review required')
if 'docs' not in st.session_state: st.session_state.docs={}
docs=st.session_state.docs
files=st.file_uploader('Upload synthetic or authorized documents',type=['pdf','docx','txt'],accept_multiple_files=True)
if st.button('Process uploads'):
    for f in files or []:
        try:
            if f.size>10*1024*1024: raise ValueError('File exceeds 10 MB')
            d=inspect(f.name,f.getvalue())
            if d['hash'] in docs: st.warning(f'Duplicate skipped: {f.name}')
            else: docs[d['hash']]=d
        except Exception as e: st.error(f'{f.name}: {e}')
if st.button('Clear session documents'):
    docs.clear(); st.rerun()
cols=st.columns(3)
cols[0].metric('Unique documents',len(docs)); cols[1].metric('Reviewed',sum(d['status']=='Reviewed' for d in docs.values())); cols[2].metric('Pending',sum(d['status']=='Pending' for d in docs.values()))
q=st.text_input('Search document text (literal keyword)')
visible=[d for d in docs.values() if matches(d['text'],q)]
fields=['name','category','status','extraction','emails','phones','notes']
if visible:
    st.dataframe(pd.DataFrame([{k:d[k] for k in fields} for d in visible]),hide_index=True)
    key=st.selectbox('Review document',[d['hash'] for d in visible],format_func=lambda k:docs[k]['name'])
    d=docs[key]
    st.text_area('Extracted text',d['text'],height=240,disabled=True,key='preview'+key)
    with st.form('review'+key):
        categories=['Contract','Financial','Correspondence','Policy','Unclassified']
        category=st.selectbox('Category (suggestion; verify manually)',categories,index=categories.index(d['category']))
        status=st.selectbox('Status',['Pending','Reviewed'],index=['Pending','Reviewed'].index(d['status']))
        notes=st.text_area('Reviewer notes',d['notes'])
        if st.form_submit_button('Save review'):
            d.update(category=category,status=status,notes=notes); st.rerun()
else: st.info('No matching documents. Upload sample files to begin.')
if docs:
    buf=io.BytesIO(); pd.DataFrame([{k:safe_cell(d[k]) for k in fields} for d in docs.values()]).to_excel(buf,index=False,engine='openpyxl')
    st.download_button('Export all review metadata to Excel',buf.getvalue(),'review_report.xlsx')
st.caption('Keyword categories and contact-pattern counts are heuristic, not legal findings. Scanned PDFs require OCR, which is not included. Session data is not persistent.')
