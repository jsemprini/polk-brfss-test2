"""Execute exact Python notebook cells sequentially and record outputs without a kernel.
This verifies the code cells in one shared process; it does not test the Colab UI.
Usage: python execute_notebook.py --data-dir /path/to/data
"""
from pathlib import Path
import argparse,base64,contextlib,io,json,os
HERE=Path(__file__).resolve().parent

def main():
 p=argparse.ArgumentParser();p.add_argument('--data-dir',type=Path);a=p.parse_args()
 if a.data_dir:os.environ['BRFSS_DATA_DIR']=str(a.data_dir.resolve())
 path=HERE/'NCI_Benchmark_Audit.ipynb';nb=json.loads(path.read_text());ns={'__name__':'__main__'};old=Path.cwd();os.chdir(HERE)
 try:
  count=0
  for cell in nb['cells']:
   if cell['cell_type']!='code':continue
   count+=1;outputs=[];out=io.StringIO();err=io.StringIO()
   def display(*items):
    for item in items:
     if item.__class__.__name__=='Image' and isinstance(item.data,bytes):data={'image/png':base64.b64encode(item.data).decode(),'text/plain':'<audit figure>'}
     else:
      data={'text/plain':repr(item)}
      if hasattr(item,'_repr_html_'):data['text/html']=item._repr_html_()
     outputs.append(dict(output_type='display_data',data=data,metadata={}))
   ns['display']=display
   with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):exec(compile(''.join(cell['source']),f'<cell-{count}>','exec'),ns)
   if out.getvalue():outputs.insert(0,dict(output_type='stream',name='stdout',text=out.getvalue()))
   if err.getvalue():outputs.append(dict(output_type='stream',name='stderr',text=err.getvalue()))
   cell['outputs']=outputs;cell['execution_count']=count;print('Executed cell',count,flush=True)
  nb['metadata']['audit_execution']=dict(method='Exact Python cells in a shared interpreter; not a Jupyter kernel',cells=count,status='pass',colab_ui_tested=False)
  path.write_text(json.dumps(nb,indent=1));print('Notebook cells passed')
 finally:os.chdir(old)
if __name__=='__main__':main()
