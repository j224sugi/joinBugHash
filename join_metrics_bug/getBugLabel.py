#gitProjectのissueにおけるbug一覧を入手する
import os
import shutil
import subprocess

def getBugLabel(gitProject,outPutFolder):
    if not os.path.isdir(outPutFolder):
        os.makedirs(outPutFolder)
    gitcheckout="git checkout master"
    subprocess.run(gitcheckout.split(),cwd=gitProject)
    getFixLog=["gh","issue","list","-l","bug","--limit","9999","--state","closed","--json","number","--jq",".[].number"]
    bugNum=subprocess.run(getFixLog,cwd=gitProject,capture_output=True,text=True)
    with open(os.path.join(outPutFolder,"bugLabel.txt"),"w",encoding="utf-8")as f:
        f.write(bugNum.stdout)

    
    