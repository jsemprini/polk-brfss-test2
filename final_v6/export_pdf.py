"""Convert the generated Word reports to PDF with LibreOffice.
Colab: apt-get -qq update && apt-get -qq install -y libreoffice-writer
Usage: python export_pdf.py [--libreoffice /path/to/soffice]
"""
from pathlib import Path
import argparse,shutil,subprocess,tempfile
HERE=Path(__file__).resolve().parent

def main():
 p=argparse.ArgumentParser();p.add_argument('--libreoffice');a=p.parse_args()
 exe=a.libreoffice or shutil.which('soffice') or shutil.which('libreoffice')
 if not exe:raise SystemExit('Install LibreOffice Writer or supply --libreoffice. Markdown/Word generation needs no LibreOffice.')
 for source in sorted((HERE/'reports').glob('*.docx')):
  with tempfile.TemporaryDirectory() as tmp:
   profile=Path(tmp)/'profile';out=Path(tmp)/'pdf';out.mkdir()
   r=subprocess.run([exe,'-env:UserInstallation='+profile.as_uri(),'--headless','--convert-to','pdf','--outdir',str(out),str(source)],capture_output=True,text=True,check=True)
   generated=out/(source.stem+'.pdf');assert generated.is_file(),r.stdout+r.stderr
   shutil.copyfile(generated,source.with_suffix('.pdf'));print('Created',source.with_suffix('.pdf').name)
if __name__=='__main__':main()
