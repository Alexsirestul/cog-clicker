# Builds dev.html: a copy of the game with everything unlocked, using separate save slots.
s=open('index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("const SLOT_KEYS=['ftc-cog-clicker-v1','ftc-cog-clicker-s2','ftc-cog-clicker-s3'];","const SLOT_KEYS=['cog-dev-1','cog-dev-2','cog-dev-3'];")
s=s.replace("'cog-slot'","'cog-dev-slot'")
load="try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&typeof s==='object'){if(!s.life)s.life=s.total;if(!s.lclicks)s.lclicks=s.clicks;st=fixSave(Object.assign(st,s))}}catch(e){}"
rep(load,load+"""
const devAll=()=>{const big=1e30;PARTS.forEach(p=>st.owned[p.id]=Math.max(st.owned[p.id]||0,100));st.ups=UPS.map(u=>u.id);st.tools=TOOLS.map(t=>t.id);st.skills=SK.map(s=>s.id);st.trophies=Math.max(st.trophies,SK.reduce((a,s)=>a+(s.cost||0),0)+50);st.lab={done:LAB.map(l=>l.id),cur:null,end:0};st.skinsGot=SKIN_INFO.map(s=>s[0]);st.ach=ACH.map(a=>a.id);st.pts=Math.max(st.pts,big);st.total=Math.max(st.total,big);st.life=Math.max(st.life,big);st.season=Math.max(st.season,5);if(!st.team)st.team='Dev Team';st.shards=Math.max(st.shards||0,5000);st.dev=1};
if(!st.dev)devAll();
window.devAll=()=>{devAll();save();try{sessionStorage.setItem('cog-skip','1')}catch(e){}location.reload()};
window.devPts=()=>{st.pts+=1e30;st.total+=1e30;st.life+=1e30;st.shards=(st.shards||0)+1000};
""")
rep("<title>Cog Clicker</title>","<title>Cog Clicker (dev)</title>")
i=s.rindex('</body>')
s=s[:i]+"""<div id="devBar" style="position:fixed;left:50%;transform:translateX(-50%);bottom:8px;z-index:30;display:flex;gap:6px;font:600 12px system-ui,sans-serif">
<span style="background:#d7263d;color:#fff;padding:6px 8px;border-radius:8px">DEV</span>
<button onclick="devPts()" style="background:#1b2a2e;color:#fff;border:0;padding:6px 10px;border-radius:8px;cursor:pointer">+1e30 points</button>
<button onclick="devAll()" style="background:#1b2a2e;color:#fff;border:0;padding:6px 10px;border-radius:8px;cursor:pointer">Unlock all</button>
</div>
"""+s[i:]
open('dev.html','w').write(s)
print('ok',len(s))
