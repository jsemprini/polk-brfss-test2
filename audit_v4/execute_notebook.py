"""Execute the notebook's exact Python cells without kernel sockets.

This is a transparent fallback for environments that disallow Jupyter sockets.
It records outputs and execution counts, and explicitly labels the execution method.
It does not verify the Colab UI or a Jupyter kernel runtime.
"""
from pathlib import Path
import argparse,contextlib,io,os,traceback
import nbformat

def execute(path,work_dir):
 path=Path(path).resolve();work=Path(work_dir).resolve();work.mkdir(parents=True,exist_ok=True)
 nb=nbformat.read(path,as_version=4);ns={'__name__':'__main__'};old=Path.cwd();os.chdir(work)
 try:
  count=0
  for cell in nb.cells:
   if cell.cell_type!='code':continue
   count+=1;outputs=[];stdout=io.StringIO();stderr=io.StringIO()
   def display(*objects):
    for obj in objects:
     data={'text/plain':repr(obj)}
     if hasattr(obj,'_repr_html_'):
      html=obj._repr_html_()
      if html:data['text/html']=html
     outputs.append(nbformat.v4.new_output('display_data',data=data,metadata={}))
   ns['display']=display
   with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):exec(compile(cell.source,f'<notebook-cell-{count}>','exec'),ns)
   if stdout.getvalue():outputs.insert(0,nbformat.v4.new_output('stream',name='stdout',text=stdout.getvalue()))
   if stderr.getvalue():outputs.append(nbformat.v4.new_output('stream',name='stderr',text=stderr.getvalue()))
   cell.execution_count=count;cell.outputs=outputs
   print('Executed code cell',count,flush=True)
  nb.metadata['audit_execution']={'method':'Sequential exact Python cells in one shared process; no Jupyter kernel','cells':count,'status':'pass','limitation':'Jupyter TCP and IPC sockets are prohibited in the verification environment. Colab UI was not tested.'}
  nbformat.write(nb,path);print('All exact notebook cells completed; execution method recorded.')
 finally:os.chdir(old)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('notebook');p.add_argument('--work-dir',default='.cache/notebook');a=p.parse_args();execute(a.notebook,a.work_dir)
