"""RFC 3161 receipts for a local file or a public release. Python 3.9+."""
from pathlib import Path
import argparse, datetime as dt, hashlib, json, os, re, shutil, subprocess as sp, tempfile, time, zipfile

HERE = Path(__file__).resolve().parent
CA = HERE / 'root.pem'
PIN = 'a6379e7cecc05faa3cbf076013d745e327bbbaa38c0b9af22469d4701d18aabc'
RECEIPT = 'timestamp-rfc3161.zip'
def call(*cmd, data=None, token=False):
    env = os.environ.copy()
    if not token:
        for key in ['GH_TOKEN','GITHUB_TOKEN','GH_ENTERPRISE_TOKEN','GITHUB_ENTERPRISE_TOKEN']:
            env.pop(key,None)
    return sp.check_output(cmd, input=data,env=env)
def need(x,reason):
    if not x: raise ValueError(reason)
def sha(x):
    return hashlib.sha256(x).hexdigest()
def check_ca():
    der=call('openssl','x509','-in',CA,'-outform','DER')
    need(sha(der)==PIN,'Unexpected FreeTSA root certificate')
def verify(doc,query,response):
    check_ca()
    for arg,p in [('-queryfile',query),('-data',doc)]:
        call('openssl','ts','-verify',arg,p,'-in',response,'-CAfile',CA)
    info=call('openssl','ts','-reply','-in',response,'-text').decode()
    need('Status: Granted' in info and 'Hash Algorithm: sha256' in info,'Unexpected timestamp response')
    print(sha(doc.read_bytes()),doc.name)
    print(next(l for l in info.splitlines() if l.startswith('Time stamp:')))
    print('RFC 3161 response matches both the original file and the request, including its nonce.')
def stamp(doc,query,response):
    check_ca()
    need(not query.exists() and not response.exists(),'Preserve earlier receipts. Use new names.')
    with tempfile.TemporaryDirectory() as d:
        q=Path(d)/'q'; t=Path(d)/'t'
        call('openssl','ts','-query','-data',doc,'-sha256','-cert','-out',q)
        call('curl','--fail','--silent','--show-error','--connect-timeout','12','--max-time','60',
             '--retry','3','--retry-delay','5','--retry-all-errors','-H','Content-Type: application/timestamp-query',
             '--data-binary','@'+str(q),'https://freetsa.org/tsr','--output',t)
        verify(doc,q,t)
        with query.open('xb') as f:f.write(q.read_bytes())
        with response.open('xb') as f:f.write(t.read_bytes())
def gh(*args):
    return call('gh',*args,token=True)
def api(path):
    return json.loads(gh('api',path))
def release(repo,tag,upload):
    need(re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo),'Invalid repository')
    need(re.fullmatch(r'[a-zA-Z0-9][A-Za-z0-9._-]{0,90}',tag),'Invalid tag')
    root='repos/'+repo
    rel=api(root+'/releases/tags/'+tag)
    need(not rel['draft'] and rel['published_at'] and rel['tag_name']==tag,'Release must be published')
    assets={a['name']:a for a in rel['assets']}
    need(len(assets)==len(rel['assets']) and len(assets)<30,'Unexpected asset count')
    ref=api(root+'/git/ref/tags/'+tag)['object']
    if ref['type']=='tag':ref=api(root+'/git/tags/'+ref['sha'])['object']
    need(ref['type']=='commit','Expected a commit')
    commit=api(root+'/git/commits/'+ref['sha'])
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        doc=d/'release.json'; query=d/'release.tsq'; response=d/'release.tsr'
        bundle=d/RECEIPT
        files={}
        for name,a in sorted(assets.items()):
            if name==RECEIPT:continue
            need(a['state']=='uploaded','Incomplete release asset')
            raw=gh('api',root+'/releases/assets/'+str(a['id']),'-H','Accept: application/octet-stream')
            digest=sha(raw)
            need(len(raw)==a['size'] and (not a.get('digest') or a['digest']=='sha256:'+digest),'Asset mismatch')
            files[name]=digest
        need(files,'Attach at least one paper, proof, or archive before publication.')
        manifest={'repository':repo,'release':tag,'github_published_at_utc':rel['published_at'],
                  'commit':commit['sha'],'git_tree':commit['tree']['sha'],'sha256':files}
        data=(json.dumps(manifest,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
        if RECEIPT in assets:
            bundle.write_bytes(gh('api',root+'/releases/assets/'+str(assets[RECEIPT]['id']),'-H','Accept: application/octet-stream'))
            with zipfile.ZipFile(bundle) as z:
                for p in (doc,query,response):p.write_bytes(z.read(p.name))
            need(data==doc.read_bytes(),'Release changed since timestamp. Preserve the receipt and publish a new version.')
            verify(doc,query,response)
            print('Existing receipt verified against the live release.')
            return
        doc.write_bytes(data)
        stamp(doc,query,response)
        with zipfile.ZipFile(bundle,'w',zipfile.ZIP_DEFLATED) as z:
            for p in [doc,query,response,CA,HERE/'stamp.py']:z.write(p,p.name)
        if upload:
            gh('release','upload',tag,str(bundle),'--repo',repo)
            print('Published',repo,tag,RECEIPT)
        else:
            with Path(RECEIPT).open('xb') as f:f.write(bundle.read_bytes())
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest='op',required=True)
    for name in ['stamp','verify']:
        p=subs.add_parser(name);p.add_argument('document',type=Path)
        p.add_argument('request',type=Path);p.add_argument('response',type=Path)
    p=subs.add_parser('release')
    p.add_argument('repository');p.add_argument('tag')
    p.add_argument('--upload',action='store_true')
    a=parser.parse_args()
    if a.op=='release':release(a.repository,a.tag,a.upload)
    else:(stamp if a.op=='stamp' else verify)(a.document,a.request,a.response)
if __name__=='__main__':main()
