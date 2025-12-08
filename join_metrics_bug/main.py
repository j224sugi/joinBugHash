import getBugLabel
import getBugHash
import joinHashBug
import joinMetricsBug

gitProject="C:\\Users\\sugii syuji\\gitProject\\jsoup"
outPutFolder="C:\\Users\\sugii syuji\\joinBugHash\\jsoupMethod"
hashFile="C:\\Users\\sugii syuji\\joinBugHash\\jsoup\\logHash.txt"
metricsFile="C:\\Users\\sugii syuji\\joinBugHash\\jsoup\\allMethod.csv"
saveFile="C:\\Users\\sugii syuji\\joinBugHash\\jsoupMethod\\methodData.csv"

getBugLabel.getBugLabel(gitProject,outPutFolder)
getBugHash.getBugHash(gitProject,outPutFolder)
joinHashBug.joinHashBug(hashFile,outPutFolder)
joinMetricsBug.joinMetricsBug(metricsFile,outPutFolder,saveFile)
