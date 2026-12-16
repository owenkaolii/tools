import sys,json
code,name,note,groups=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4])
X={"I10":["ESSENCE COVERPLUS SHEEN","GARDEX PREMIUM GLOSS","GARDEX PREMIUM SEMI GLOSS","ESSENCE HI-GLOSS","MAJESTIC PURE COLOR","MAJESTIC SENSE","MAJESTIC SUPREME W&M GLOSS","MAJESTIC SUPREME W&M SMATT","MAJESTIC TRUE BEAUTY MATT","MAJESTIC TRUE BEAUTY SHEEN"],
"JS4":["JOTASHIELD ANTIFADE COLOURS","JOTASHIELD FLEX","JOTASHIELD INFINITY","JOTASHIELD ULTRA CLEAN"],
"EW":["ESSENCE EASY WIPE"],"JP":["JOTAPLAST"],"TS":["TOUGH SHIELD"],"TSM":["TOUGH SHIELD MAX"],"EH":["ESSENCE HI-GLOSS"],"JS4H":["JOTASHIELD ANTIFADE COLOURS","JOTASHIELD FLEX","JOTASHIELD INFINITY","JOTASHIELD ULTRA CLEAN","ESSENCE HI-GLOSS","TOUGH SHIELD MAX"]}
groups=[[a,b,c,[q for p in ps for q in X.get(p,[p])]] for a,b,c,ps in groups]
rows=[{"product":p,"area":a,"base":b,"colorants":c} for a,b,c,ps in groups for p in ps]
open('/home/claude/fill6/results.jsonl','a').write(json.dumps({"code":code,"name":name,"rows":rows,"note":note})+"\n")
print(len(rows))
