#1つ目で作ったbugラベルのIssueを元に，gitコメントにbugラベルが含まれるhash値を得る
import os
import subprocess

def getBugHash(gitProject,folder):
    saveFile=os.path.join(folder,"bugHashData.txt")
    if os.path.isfile(saveFile):
        os.remove(saveFile)
    with open(os.path.join(folder,"bugLabel.txt"),"r",encoding="utf-8") as f:
        issueText=f.read()
    ListIssueNum=issueText.split("\n")
    for num in ListIssueNum:
        if num=="":
            continue    
        getID=["git","log","--pretty=format:%H","--extended-regexp","--grep=#"+num+"([^0-9]|$)"]
        tmp=subprocess.run(getID,cwd=gitProject,capture_output=True,text=True)
        if len(tmp.stdout)==0:
            continue
        with open(saveFile,"a",encoding="utf-8")as f:
            f.write(tmp.stdout+"\n")

