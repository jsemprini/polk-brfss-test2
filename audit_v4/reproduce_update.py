"""Re-run all 11 main uploaded tables and compare with the delivered update."""
from pathlib import Path
import subprocess,sys,tempfile,argparse
import pandas as pd
HERE=Path(__file__).resolve().parent
def run(data_dir,out_dir):
 with tempfile.TemporaryDirectory(prefix='screening_update_') as temp:
  subprocess.run([sys.executable,str(HERE/'reference_update/make_outputs.py'),'--data-dir',str(Path(data_dir).resolve()),'--out-dir',temp],check=True)
  checks=[]
  for actual in sorted((Path(temp)/'tables').glob('*.csv')):
   expected=HERE/'reference_update/expected_tables'/actual.name
   a=pd.read_csv(actual);b=pd.read_csv(expected)
   pd.testing.assert_frame_equal(a,b,check_exact=False,rtol=1e-10,atol=1e-10)
   checks.append(dict(table=actual.name,rows=len(a),columns=len(a.columns),status='pass',rtol=1e-10,atol=1e-10))
  assert len(checks)==11
  out=Path(out_dir)/'tables';out.mkdir(parents=True,exist_ok=True);pd.DataFrame(checks).to_csv(out/'uploaded_table_reproduction.csv',index=False)
  print('PASS: all 11 uploaded main CSV tables reproduced.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data-dir',required=True);p.add_argument('--out-dir',default='outputs');a=p.parse_args();run(a.data_dir,a.out_dir)
