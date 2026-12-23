# Bygger demo/index.html (GitHub) og en kopi til Claude ud fra index.html + demo-filerne i tools/
import re,subprocess,os,sys
R=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(R)
s=open(os.path.join(ROOT,'index.html')).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
sub("var DEMO=false,DEMOAFTEN=false,DEMODATE='',DEMOHM='',DEMONOW=0,DEMOSALT='',FEAT=true,HDR2=true;/*DEMO-VARS*/",open(os.path.join(R,'demo-vars.js')).read())
sub('<!--DEMO-BAR-->',open(os.path.join(R,'demo-bar.html')).read().rstrip('\n'))
sub('/*DEMO-BLOCK*/',open(os.path.join(R,'demo-block.js')).read().rstrip('\n'))
sub("<title>Flesh and Blood klubliga</title>","<title>Klubliga demo – spilleaften</title>")
js=re.findall(r'<script>(.*?)</script>',s,re.S)[-1];open('/tmp/_d.js','w').write(js)
e=subprocess.run(['node','--check','/tmp/_d.js'],capture_output=True,text=True).stderr
if e:print(e);sys.exit(1)
open(os.path.join(ROOT,'demo','index.html'),'w').write(s.replace('<head>','<head><base href="../">',1))
for extra in (sys.argv[1:] or ['/home/claude/demo2/index.html']):
    if os.path.isdir(os.path.dirname(extra)):open(extra,'w').write(s)
print('demo ok')
