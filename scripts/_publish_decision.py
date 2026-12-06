import os,json,base64,urllib.request,time,sys
tok=os.environ['GOLDALGO_GITHUB_TOKEN']
api='https://api.github.com/repos/rishijangid165/GoldAlgoManager/contents/decisions/current.json'
h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.github+json','User-Agent':'gold-algo'}
cur=json.loads(urllib.request.urlopen(urllib.request.Request(api+'?ref=main',headers=h)).read())
body=open('/workspace/gold-algo/decisions/current.json','rb').read()
d=json.dumps({'message':sys.argv[1],'content':base64.b64encode(body).decode(),'sha':cur['sha'],'branch':'main'}).encode()
r=urllib.request.urlopen(urllib.request.Request(api,data=d,headers=dict(h,**{'Content-Type':'application/json'}),method='PUT'))
print('PUT',r.status)
