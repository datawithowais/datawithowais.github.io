import subprocess,re,urllib.parse as u
def ls(b,p=''):
    t='';r=[]
    while 1:
        x=subprocess.run(['curl','-s','-m','40',f'https://s3-eu-west-1.amazonaws.com/{b}/?list-type=2&prefix={u.quote(p)}'+(f'&continuation-token={u.quote(t,safe="")}' if t else '')],capture_output=True).stdout.decode()
        r+=re.findall(r'<Key>([^<]*)</Key><LastModified>([^<]*)</LastModified>.*?<Size>(\d+)',x); n=re.findall(r'<NextContinuationToken>([^<]*)',x)
        if not n: return r
        t=n[0]
if __name__=='__main__':
    for k in ls('crowding.data.tfl.gov.uk','BUSTO'): print(*k)
    a=ls('bus.data.tfl.gov.uk'); print(len(a)); import collections
    print(collections.Counter(k[0].split('/')[0] if '/' in k[0] else k[0] for k in a).most_common(30))
    print([k for k in a if 'schedules-' in k[0] or k[0].endswith(('.csv','.xlsx','.json')) or 'performance-route-1.' in k[0] or 'Schedule_1-' in k[0]][:30])
