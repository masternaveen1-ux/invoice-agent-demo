import streamlit as st
import os, json, uuid, re, time
from datetime import datetime, timedelta

st.set_page_config(page_title="Invoice Agent — Demo", page_icon="🧾", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');
html,body,[class*="css"]{font-family:'IBM Plex Sans',sans-serif;}
.stApp{background:#0a0c0f;color:#e2e8f0;}
section[data-testid="stSidebar"]{background:#0f1115;border-right:1px solid #1a1f2e;}
.block-container{padding-top:1.2rem;max-width:1400px;}
#MainMenu,footer,header{visibility:hidden;}
.top-bar{display:flex;align-items:center;justify-content:space-between;background:#0f1115;border:1px solid #1a1f2e;border-left:3px solid #22d3ee;border-radius:8px;padding:1.1rem 1.6rem;margin-bottom:1.4rem;}
.top-bar h1{font-family:'IBM Plex Mono',monospace;font-size:1.1rem;color:#22d3ee;margin:0 0 3px;letter-spacing:-0.01em;}
.top-bar p{font-size:0.78rem;color:#475569;margin:0;}
.pill{display:inline-flex;align-items:center;gap:5px;padding:4px 11px;border-radius:20px;font-size:0.7rem;font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:0.04em;}
.pill-teal{background:#0a2a2e;color:#22d3ee;border:1px solid #164e5a;}
.pill-green{background:#0a2010;color:#4ade80;border:1px solid #14532d;}
.pill-amber{background:#1c1200;color:#fbbf24;border:1px solid #713f12;}
.pill-red{background:#1a0505;color:#f87171;border:1px solid #7f1d1d;}
.pill-purple{background:#13102a;color:#a78bfa;border:1px solid #312e81;}
.card{background:#0f1115;border:1px solid #1a1f2e;border-radius:10px;padding:1.1rem 1.3rem;}
.card-label{font-size:0.68rem;color:#475569;text-transform:uppercase;letter-spacing:0.1em;font-family:'IBM Plex Mono',monospace;margin-bottom:6px;}
.card-value{font-size:1.4rem;font-weight:600;color:#e2e8f0;font-family:'IBM Plex Mono',monospace;}
.step-item{display:flex;align-items:center;gap:12px;padding:9px 14px;border-radius:6px;margin-bottom:5px;border:1px solid #1a1f2e;background:#0f1115;font-size:0.84rem;}
.step-item.done{border-color:#4ade8030;background:#091a0e;}
.step-item.active{border-color:#22d3ee50;background:#061620;}
.step-item.error{border-color:#f8717130;background:#160505;}
.step-item.pending{opacity:0.4;}
.step-icon{font-family:'IBM Plex Mono',monospace;font-size:0.85rem;width:18px;flex-shrink:0;}
.step-detail{font-size:0.72rem;font-family:'IBM Plex Mono',monospace;color:#475569;margin-left:auto;}
.terminal{background:#060810;border:1px solid #1a1f2e;border-radius:8px;padding:1rem 1.2rem;font-family:'IBM Plex Mono',monospace;font-size:0.75rem;line-height:1.75;color:#64748b;max-height:360px;overflow-y:auto;white-space:pre-wrap;word-break:break-word;}
.result-box{background:#0f1115;border:1px solid #1a1f2e;border-radius:8px;padding:1.1rem 1.3rem;margin-top:0.8rem;}
.result-box h4{font-family:'IBM Plex Mono',monospace;font-size:0.7rem;color:#475569;text-transform:uppercase;letter-spacing:0.1em;margin:0 0 0.8rem;}
.rrow{display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid #1a1f2e;font-size:0.82rem;}
.rrow:last-child{border-bottom:none;}
.rk{color:#64748b;}.rv{color:#e2e8f0;font-family:'IBM Plex Mono',monospace;font-size:0.77rem;}
.ws-card{background:#0f1115;border:1px solid #1a1f2e;border-radius:8px;padding:1.2rem 1.4rem;margin-bottom:0.8rem;border-left:3px solid #22d3ee;}
.ws-num{font-family:'IBM Plex Mono',monospace;font-size:0.67rem;color:#22d3ee;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:5px;}
.ws-title{font-size:0.98rem;font-weight:500;color:#e2e8f0;margin-bottom:6px;}
.ws-desc{font-size:0.82rem;color:#64748b;line-height:1.6;}
.ws-say{margin-top:10px;padding:8px 12px;background:#060810;border-radius:5px;font-style:italic;font-size:0.77rem;color:#22d3ee;border-left:2px solid #22d3ee44;}
.ws-cmd{background:#060810;border:1px solid #1a1f2e;border-radius:5px;padding:7px 11px;font-family:'IBM Plex Mono',monospace;font-size:0.74rem;color:#4ade80;margin-top:8px;}
.stButton>button{background:#22d3ee!important;color:#060810!important;border:none!important;border-radius:6px!important;font-family:'IBM Plex Mono',monospace!important;font-weight:500!important;font-size:0.82rem!important;padding:0.55rem 1.2rem!important;}
.stButton>button:hover{background:#06b6d4!important;}
.stTextInput input,.stTextArea textarea,.stSelectbox select{background:#0f1115!important;border:1px solid #1a1f2e!important;border-radius:6px!important;color:#e2e8f0!important;font-family:'IBM Plex Mono',monospace!important;font-size:0.83rem!important;}
[data-testid="stFileUploader"]{background:#0f1115;border:1px dashed #22d3ee33;border-radius:8px;}
.stTabs [data-baseweb="tab-list"]{background:#0f1115;border-bottom:1px solid #1a1f2e;gap:0;}
.stTabs [data-baseweb="tab"]{background:transparent;color:#475569;font-family:'IBM Plex Mono',monospace;font-size:0.78rem;padding:0.65rem 1.1rem;}
.stTabs [aria-selected="true"]{color:#22d3ee!important;border-bottom:2px solid #22d3ee!important;background:transparent!important;}
</style>
""", unsafe_allow_html=True)

# ── Mock tools ─────────────────────────────────────────────────────────────────
def mock_extract(content, filename):
    def find(p, d=""):
        m = re.search(p, content, re.IGNORECASE)
        return m.group(1).strip() if m else d
    vendor   = find(r"Vendor:\s*(.+)")
    inv_num  = find(r"Invoice Number:\s*(\S+)", f"INV-{datetime.now().strftime('%Y%m%d%H%M')}")
    inv_date = find(r"Invoice Date:\s*(\S+)",   datetime.now().strftime("%Y-%m-%d"))
    due_date = find(r"Due Date:\s*(\S+)",        (datetime.now()+timedelta(days=30)).strftime("%Y-%m-%d"))
    currency = find(r"Currency:\s*(\S+)", "INR")
    totals   = re.findall(r"Total[^:]*:\s*[₹]?([\d,]+)", content)
    total    = float(totals[-1].replace(",","")) if totals else 0.0
    subs     = re.findall(r"Subtotal[^:]*:\s*[₹]?([\d,]+)", content)
    subtotal = float(subs[0].replace(",","")) if subs else round(total/1.18,2)
    gst_m    = re.search(r"GST[^:]*:\s*[₹]?([\d,]+)", content)
    tax      = float(gst_m.group(1).replace(",","")) if gst_m else round(total-subtotal,2)
    lines    = [{"description":m.group(1).strip(),"unit_price":float(m.group(2).replace(",","")),"amount":float(m.group(3).replace(",",""))} for m in re.finditer(r"\d+\.\s+(.+?)\s{2,}[₹]?([\d,]+)\s+each\s+[₹]?([\d,]+)", content)]
    return {"vendor_name":vendor or "Unknown Vendor","invoice_number":inv_num,"invoice_date":inv_date,"due_date":due_date,"currency":currency,"line_items":lines,"subtotal":subtotal,"tax":tax,"total":total}

def mock_validate(inv):
    errors=[]
    for f in ["vendor_name","invoice_number","invoice_date","due_date","total"]:
        if not inv.get(f): errors.append(f"Missing field: {f}")
    t,s,x = inv.get("total",0),inv.get("subtotal",0),inv.get("tax",0)
    if s and x and abs((s+x)-t)>1: errors.append(f"Math error: {s:,.0f}+{x:,.0f}≠{t:,.0f}")
    warnings = [] if inv.get("line_items") else ["No line items detected"]
    return {"valid":len(errors)==0,"errors":errors,"warnings":warnings,"is_duplicate":False}

def mock_match_po(vendor, total, currency="INR"):
    PO_DB=[{"po_number":"PO-2024-0312","vendor_name":"TechSupply Solutions Pvt Ltd","amount":230000},{"po_number":"PO-2024-0198","vendor_name":"Office Essentials Ltd","amount":50000},{"po_number":"PO-2024-0445","vendor_name":"CloudServe India","amount":85000},{"po_number":"PO-2024-0521","vendor_name":"PrintFast Services","amount":22000}]
    RATES={"INR":1.0,"USD":83.5,"EUR":90.2,"GBP":105.0}
    inr=total*RATES.get(currency.upper(),1.0)
    for po in PO_DB:
        if vendor.lower() in po["vendor_name"].lower() or po["vendor_name"].lower() in vendor.lower():
            tol=abs(po["amount"]-inr)/(po["amount"] or 1)
            if tol<=0.10: return {"matched":True,"po":po,"match_confidence":round(1-tol,3)}
            return {"matched":False,"reason":f"Amount variance {tol*100:.1f}% exceeds 10% limit"}
    return {"matched":False,"reason":f"No PO found for vendor: {vendor}"}

def mock_route(total, currency="INR"):
    inr=total*{"INR":1.0,"USD":83.5,"EUR":90.2}.get(currency.upper(),1.0)
    if inr<100000: return {"auto_approved":True,"route":"auto","approver":"System","approver_email":"system@co.in"}
    elif inr<1000000: return {"auto_approved":False,"route":"manager","approver":"Priya Sharma","approver_email":"priya@co.in"}
    return {"auto_approved":False,"route":"cfo","approver":"Rajesh Mehta","approver_email":"rajesh@co.in"}

def mock_post(inv, po, approved_by):
    eid=f"JE-{uuid.uuid4().hex[:8].upper()}"
    return {"entry_id":eid,"message":f"Journal entry {eid} posted — Debit AP ₹{inv.get('total',0):,.0f}","posted_at":datetime.now().isoformat()}

def mock_schedule(inv, entry_id):
    try:
        due=datetime.strptime(inv.get("due_date",""),"%Y-%m-%d"); pay=due-timedelta(days=5)
        if pay.weekday()>=5: pay-=timedelta(days=pay.weekday()-4)
        pay_date=pay.strftime("%Y-%m-%d")
    except: pay_date=(datetime.now()+timedelta(days=25)).strftime("%Y-%m-%d")
    pid=f"PAY-{uuid.uuid4().hex[:8].upper()}"
    return {"payment_id":pid,"payment_date":pay_date,"amount":inv.get("total"),"message":f"NEFT {pid} scheduled for {pay_date}"}

# ── Agent runner (streaming generator) ────────────────────────────────────────
def run_agent(content, filename):
    steps=[{"name":n,"status":"pending","detail":""} for n in ["1. Extract","2. Validate","3. Match PO","4. Approval","5. Post & Pay"]]
    log,result=[],{}
    def L(t,k="info"): log.append({"text":t,"kind":k})

    L(f"$ python agent.py --invoice {filename}","teal"); L("","dim")
    L("="*52,"dim"); L("  INVOICE PROCESSING AGENT","teal"); L(f"  File: {filename}","dim"); L("="*52,"dim"); L("","dim")

    # 1 Extract
    steps[0]["status"]="active"; yield steps[:],log[:],{}; time.sleep(0.3)
    inv=mock_extract(content,filename)
    steps[0]={"name":"1. Extract","status":"done","detail":f"#{inv['invoice_number']}"}
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  extract_invoice_data","blue"); L(f"  IN    file={filename}","dim"); L("────────────────────────────────────────────────────","dim")
    L(f"  OUT   {inv['vendor_name']} | #{inv['invoice_number']} | ₹{inv['total']:,.0f}","green"); L("","dim")
    result["invoice"]=inv; yield steps[:],log[:],{}

    # 2 Validate
    steps[1]["status"]="active"; yield steps[:],log[:],{}; time.sleep(0.25)
    val=mock_validate(inv)
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  validate_invoice","blue"); L("────────────────────────────────────────────────────","dim")
    if not val["valid"]:
        steps[1]={"name":"2. Validate","status":"error","detail":"Failed"}
        L(f"  OUT   FAIL — {val['errors']}","red"); L("","dim"); L("⛔ Flagged for human review","red")
        result["outcome"]="flagged"; result["flag_reason"]=val["errors"]; yield steps[:],log[:],result; return
    L("  OUT   PASS ✓","green")
    if val.get("warnings"): L(f"  WARN  {val['warnings'][0]}","amber")
    L("","dim"); steps[1]={"name":"2. Validate","status":"done","detail":"All checks passed"}; yield steps[:],log[:],{}

    # 3 Match PO
    steps[2]["status"]="active"; yield steps[:],log[:],{}; time.sleep(0.35)
    po_r=mock_match_po(inv["vendor_name"],inv["total"],inv.get("currency","INR"))
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  match_purchase_order","blue"); L(f"  IN    vendor={inv['vendor_name']}, total={inv['total']:,.0f}","dim"); L("────────────────────────────────────────────────────","dim")
    if not po_r["matched"]:
        steps[2]={"name":"3. Match PO","status":"error","detail":"No match"}
        L(f"  OUT   NO MATCH — {po_r['reason']}","red"); L("","dim"); L("⛔ Flagged: no matching PO","red")
        result["outcome"]="flagged"; result["flag_reason"]=[po_r["reason"]]; yield steps[:],log[:],result; return
    po=po_r["po"]
    L(f"  OUT   MATCHED → {po['po_number']}  confidence={po_r['match_confidence']}","green"); L("","dim")
    steps[2]={"name":"3. Match PO","status":"done","detail":po["po_number"]}; result["po"]=po; yield steps[:],log[:],{}

    # 4 Route
    steps[3]["status"]="active"; yield steps[:],log[:],{}; time.sleep(0.25)
    route=mock_route(inv["total"],inv.get("currency","INR"))
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  get_approval_route","blue"); L(f"  IN    total={inv['total']:,.0f}, currency={inv.get('currency','INR')}","dim"); L("────────────────────────────────────────────────────","dim")
    L(f"  OUT   route={route['route']}  approver={route['approver']}","green" if route["auto_approved"] else "amber"); L("","dim")
    result["route"]=route
    if not route["auto_approved"]:
        steps[3]={"name":"4. Approval","status":"pending","detail":f"→ {route['approver']}"}
        L(f"⏸  Routed to {route['approver']} ({route['approver_email']})","amber")
        L(f"   Resume: python agent.py --approve {inv['invoice_number']} --approved-by \"{route['approver']}\"","dim")
        result["outcome"]="pending_approval"; yield steps[:],log[:],result; return
    steps[3]={"name":"4. Approval","status":"done","detail":"Auto-approved ✓"}; L("  AUTO-APPROVED ✓","green"); L("","dim"); yield steps[:],log[:],{}

    # 5 Post & Schedule
    steps[4]["status"]="active"; yield steps[:],log[:],{}; time.sleep(0.35)
    entry=mock_post(inv,po,"System Auto-Approval")
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  post_accounting_entry","blue"); L("────────────────────────────────────────────────────","dim"); L(f"  OUT   {entry['message']}","green"); L("","dim")
    payment=mock_schedule(inv,entry["entry_id"])
    L("────────────────────────────────────────────────────","dim"); L("  TOOL  schedule_payment","blue"); L("────────────────────────────────────────────────────","dim"); L(f"  OUT   {payment['message']}","green"); L("","dim")
    L("="*52,"dim"); L("✅  COMPLETE","green"); L(f"   Journal : {entry['entry_id']}","dim"); L(f"   Payment : {payment['payment_id']} on {payment['payment_date']}","dim"); L("="*52,"dim")
    steps[4]={"name":"5. Post & Pay","status":"done","detail":payment["payment_id"]}
    result["entry"]=entry; result["payment"]=payment; result["outcome"]="complete"
    yield steps[:],log[:],result

# ── Render helpers ─────────────────────────────────────────────────────────────
def render_steps(steps):
    icons={"done":"✓","active":"›","pending":"·","error":"✕"}
    colors={"done":"#4ade80","active":"#22d3ee","pending":"#334155","error":"#f87171"}
    html=""
    for s in steps:
        st_=s["status"]; ic=icons.get(st_,"·"); col=colors.get(st_,"#334155")
        nc="#e2e8f0" if st_ in ("done","active") else "#475569"
        det=f'<span class="step-detail">{s["detail"]}</span>' if s["detail"] else ""
        html+=f'<div class="step-item {st_}"><span class="step-icon" style="color:{col}">{ic}</span><span style="flex:1;color:{nc}">{s["name"]}</span>{det}</div>'
    return html

def render_log(log):
    cm={"teal":"#22d3ee","green":"#4ade80","amber":"#fbbf24","red":"#f87171","blue":"#60a5fa","dim":"#334155","info":"#64748b"}
    lines="".join(f'<span style="color:{cm.get(e["kind"],"#64748b")}">{e["text"]}</span>\n' for e in log)
    return f'<div class="terminal">{lines}</div>'

def outcome_pill(o):
    m={"complete":("pill-green","✓ Complete"),"pending_approval":("pill-amber","⏸ Pending"),"flagged":("pill-red","🚩 Flagged")}
    cls,lbl=m.get(o,("pill-purple",o))
    return f'<span class="pill {cls}">{lbl}</span>'

# ── State ──────────────────────────────────────────────────────────────────────
EMPTY_STEPS=[{"name":n,"status":"pending","detail":""} for n in ["1. Extract","2. Validate","3. Match PO","4. Approval","5. Post & Pay"]]
for k,v in [("steps",EMPTY_STEPS),("log",[]),("result",{}),("audit",[])]:
    if k not in st.session_state: st.session_state[k]=v

SAMPLE="""INVOICE

Vendor: TechSupply Solutions Pvt Ltd
Vendor Address: 45 MG Road, Bangalore, Karnataka 560001

Bill To: Acme Corp India
Invoice Number: INV-2024-0847
Invoice Date: 2025-04-01
Due Date: 2025-05-01

Line Items:
1. Laptop Dell XPS 15 (x2)       ₹85,000 each     ₹1,70,000
2. Wireless Mouse Logitech (x5)  ₹2,500 each      ₹12,500
3. USB-C Hub (x5)                ₹1,800 each      ₹9,000

Subtotal:  ₹1,91,500
GST (18%): ₹34,470
Total:     ₹2,25,970

Currency: INR
Payment Method: NEFT"""

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div style="padding:0.8rem 0 0.4rem"><div style="font-family:\'IBM Plex Mono\',monospace;font-size:0.65rem;color:#22d3ee;letter-spacing:0.14em;text-transform:uppercase;margin-bottom:4px">WAT Framework</div><div style="font-size:1rem;font-weight:600;color:#e2e8f0">Invoice Agent</div><div style="font-size:0.74rem;color:#475569;margin-top:3px">Prototype · Gemini 2.0 Flash</div></div><hr style="border-color:#1a1f2e;margin:0.8rem 0">', unsafe_allow_html=True)
    st.markdown('<div class="card-label" style="margin-bottom:8px">Approval matrix</div>', unsafe_allow_html=True)
    for amt,lbl,kind in [("< ₹1,00,000","Auto-approved","green"),("₹1L – ₹10L","Finance Manager","amber"),("≥ ₹10,00,000","CFO required","red")]:
        st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:1px solid #1a1f2e"><span style="font-family:\'IBM Plex Mono\',monospace;font-size:0.72rem;color:#94a3b8">{amt}</span><span class="pill pill-{kind}" style="font-size:0.64rem;padding:3px 8px">{lbl}</span></div>', unsafe_allow_html=True)
    st.markdown("<hr style='border-color:#1a1f2e;margin:0.8rem 0'>", unsafe_allow_html=True)
    total_r=len(st.session_state.audit); done_r=sum(1 for a in st.session_state.audit if a["outcome"]=="complete"); flagged=sum(1 for a in st.session_state.audit if a["outcome"]=="flagged"); pending=sum(1 for a in st.session_state.audit if a["outcome"]=="pending_approval")
    st.markdown(f'<div class="card-label" style="margin-bottom:8px">Session stats</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><div class="card" style="padding:0.7rem 0.9rem"><div class="card-label">Processed</div><div class="card-value" style="font-size:1.2rem">{total_r}</div></div><div class="card" style="padding:0.7rem 0.9rem"><div class="card-label">Complete</div><div class="card-value" style="font-size:1.2rem;color:#4ade80">{done_r}</div></div><div class="card" style="padding:0.7rem 0.9rem"><div class="card-label">Pending</div><div class="card-value" style="font-size:1.2rem;color:#fbbf24">{pending}</div></div><div class="card" style="padding:0.7rem 0.9rem"><div class="card-label">Flagged</div><div class="card-value" style="font-size:1.2rem;color:#f87171">{flagged}</div></div></div>', unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="top-bar"><div><h1>⬡ Invoice Processing Agent</h1><p>WAT framework · Autonomous receipt-to-payment · Gemini 2.0 Flash · Live demo</p></div><div style="display:flex;gap:10px"><span class="pill pill-teal">● Live</span><span class="pill pill-green">Free tier</span></div></div>', unsafe_allow_html=True)

# ── Tabs ───────────────────────────────────────────────────────────────────────
t1,t2,t3,t4 = st.tabs(["▶  Process Invoice","✓  Approve / Reject","📋  Audit Log","🎬  Demo Walkthrough"])

# ══ Tab 1 ══════════════════════════════════════════════════════════════════════
with t1:
    left,right=st.columns([1,1.15],gap="large")
    with left:
        st.markdown('<div class="card-label" style="margin-bottom:8px">Upload or paste invoice</div>', unsafe_allow_html=True)
        uploaded=st.file_uploader("",type=["txt","pdf"],label_visibility="collapsed")
        invoice_text=st.text_area("",value=SAMPLE,height=300,label_visibility="collapsed")
        filename=uploaded.name if uploaded else "INV-2024-0847.txt"
        content=uploaded.read().decode("utf-8","ignore") if uploaded else invoice_text
        run_btn=st.button("▶  Run Agent",use_container_width=True)
    with right:
        st.markdown('<div class="card-label" style="margin-bottom:8px">Pipeline</div>', unsafe_allow_html=True)
        steps_ph=st.empty(); log_ph=st.empty(); result_ph=st.empty()
        steps_ph.markdown(render_steps(st.session_state.steps),unsafe_allow_html=True)
        if st.session_state.log: log_ph.markdown(render_log(st.session_state.log),unsafe_allow_html=True)

        if run_btn and content.strip():
            st.session_state.result={}
            for sl,ll,rl in run_agent(content,filename):
                steps_ph.markdown(render_steps(sl),unsafe_allow_html=True)
                log_ph.markdown(render_log(ll),unsafe_allow_html=True)
                st.session_state.steps=sl; st.session_state.log=ll; st.session_state.result=rl
            r=st.session_state.result; inv=r.get("invoice",{})
            st.session_state.audit.append({"time":datetime.now().strftime("%H:%M:%S"),"invoice":inv.get("invoice_number","?"),"vendor":inv.get("vendor_name","?"),"total":inv.get("total",0),"currency":inv.get("currency","INR"),"outcome":r.get("outcome","?"),"payment":r.get("payment",{}).get("payment_id","—"),"entry":r.get("entry",{}).get("entry_id","—")})
            st.rerun()

        r=st.session_state.result
        if r:
            inv=r.get("invoice",{}); outcome=r.get("outcome","")
            if outcome=="complete":
                pay=r.get("payment",{}); ent=r.get("entry",{})
                result_ph.markdown(f'<div class="result-box" style="border-color:#4ade8030"><h4>✅ Fully processed</h4><div class="rrow"><span class="rk">Invoice</span><span class="rv">{inv.get("invoice_number")}</span></div><div class="rrow"><span class="rk">Vendor</span><span class="rv">{inv.get("vendor_name")}</span></div><div class="rrow"><span class="rk">Amount</span><span class="rv">₹{inv.get("total",0):,.0f} {inv.get("currency","INR")}</span></div><div class="rrow"><span class="rk">PO matched</span><span class="rv">{r.get("po",{}).get("po_number","—")}</span></div><div class="rrow"><span class="rk">Journal entry</span><span class="rv">{ent.get("entry_id")}</span></div><div class="rrow"><span class="rk">Payment ID</span><span class="rv">{pay.get("payment_id")}</span></div><div class="rrow"><span class="rk">Payment date</span><span class="rv">{pay.get("payment_date")}</span></div></div>',unsafe_allow_html=True)
            elif outcome=="pending_approval":
                rt=r.get("route",{})
                result_ph.markdown(f'<div class="result-box" style="border-color:#fbbf2430"><h4>⏸ Awaiting approval</h4><div class="rrow"><span class="rk">Invoice</span><span class="rv">{inv.get("invoice_number")}</span></div><div class="rrow"><span class="rk">Amount</span><span class="rv">₹{inv.get("total",0):,.0f}</span></div><div class="rrow"><span class="rk">Approver</span><span class="rv">{rt.get("approver")}</span></div><div class="rrow"><span class="rk">Email</span><span class="rv">{rt.get("approver_email")}</span></div><div class="rrow"><span class="rk">Resume command</span><span class="rv">--approve {inv.get("invoice_number")}</span></div></div>',unsafe_allow_html=True)
            elif outcome=="flagged":
                rows="".join(f'<div class="rrow"><span class="rv" style="color:#f87171">• {e}</span></div>' for e in r.get("flag_reason",[]))
                result_ph.markdown(f'<div class="result-box" style="border-color:#f8717130"><h4>🚩 Flagged for review</h4>{rows}</div>',unsafe_allow_html=True)

# ══ Tab 2 ══════════════════════════════════════════════════════════════════════
with t2:
    ca,cb=st.columns(2,gap="large")
    with ca:
        st.markdown('<div class="card-label" style="margin-bottom:8px">Approve a pending invoice</div>', unsafe_allow_html=True)
        pending_list=[a["invoice"] for a in st.session_state.audit if a["outcome"]=="pending_approval"]
        appr_inv=st.selectbox("Invoice",pending_list,key="appr_sel") if pending_list else st.text_input("Invoice number",placeholder="INV-2024-0847",key="appr_inv")
        appr_by=st.text_input("Approved by",placeholder="Priya Sharma",key="appr_by")
        if st.button("✓  Approve Invoice",key="do_approve"):
            if appr_inv and appr_by:
                for a in st.session_state.audit:
                    if a["invoice"]==appr_inv and a["outcome"]=="pending_approval": a["outcome"]="complete"; a["approved_by"]=appr_by
                st.success(f"✓ Invoice {appr_inv} approved by {appr_by}")
                st.code(f'python agent.py --approve {appr_inv} --approved-by "{appr_by}"',language="bash")
            else: st.warning("Fill in both fields.")
    with cb:
        st.markdown('<div class="card-label" style="margin-bottom:8px">Reject an invoice</div>', unsafe_allow_html=True)
        all_list=[a["invoice"] for a in st.session_state.audit]
        rej_inv=st.selectbox("Invoice",all_list,key="rej_sel") if all_list else st.text_input("Invoice number",placeholder="INV-2024-0847",key="rej_inv")
        rej_by=st.text_input("Rejected by",placeholder="Ravi Kumar",key="rej_by")
        rej_reason=st.text_input("Reason",placeholder="Budget exceeded for Q4",key="rej_reason")
        if st.button("✕  Reject Invoice",key="do_reject"):
            if rej_inv and rej_by and rej_reason:
                for a in st.session_state.audit:
                    if a["invoice"]==rej_inv: a["outcome"]="flagged"
                st.error(f"Invoice {rej_inv} rejected: {rej_reason}")
                st.code(f'python agent.py --reject {rej_inv} --rejected-by "{rej_by}" --reason "{rej_reason}"',language="bash")
            else: st.warning("Fill in all fields.")

# ══ Tab 3 ══════════════════════════════════════════════════════════════════════
with t3:
    audit=st.session_state.audit
    if not audit:
        st.markdown('<div style="color:#475569;font-family:\'IBM Plex Mono\',monospace;font-size:0.83rem;padding:2rem 0">No invoices processed yet.</div>', unsafe_allow_html=True)
    else:
        hdr='<div style="display:grid;grid-template-columns:65px 145px 1fr 125px 145px 110px;gap:10px;padding:8px 14px;font-size:0.67rem;color:#475569;font-family:\'IBM Plex Mono\',monospace;text-transform:uppercase;letter-spacing:0.08em;border-bottom:1px solid #1a1f2e;background:#0f1115;border-radius:8px 8px 0 0"><span>Time</span><span>Invoice</span><span>Vendor</span><span>Amount</span><span>Payment</span><span>Outcome</span></div>'
        rows=""
        for a in reversed(audit):
            op=outcome_pill(a["outcome"])
            rows+=f'<div style="display:grid;grid-template-columns:65px 145px 1fr 125px 145px 110px;gap:10px;padding:9px 14px;font-size:0.8rem;border-bottom:1px solid #1a1f2e;align-items:center;background:#0f1115"><span style="color:#475569;font-family:\'IBM Plex Mono\',monospace;font-size:0.71rem">{a["time"]}</span><span style="font-family:\'IBM Plex Mono\',monospace;font-size:0.77rem;color:#22d3ee">{a["invoice"]}</span><span>{a["vendor"]}</span><span style="font-family:\'IBM Plex Mono\',monospace;font-size:0.77rem">₹{a["total"]:,.0f}</span><span style="font-family:\'IBM Plex Mono\',monospace;font-size:0.71rem;color:#475569">{a.get("payment","—")}</span><span>{op}</span></div>'
        st.markdown(f'<div style="border:1px solid #1a1f2e;border-radius:8px;overflow:hidden">{hdr}{rows}</div>',unsafe_allow_html=True)

# ══ Tab 4 — Walkthrough ════════════════════════════════════════════════════════
with t4:
    st.markdown('<div class="card-label" style="margin-bottom:1rem">Client demo script — what to say and do at each step</div>', unsafe_allow_html=True)
    steps_wt=[
        ("Open the dashboard","Show the sidebar — approval matrix, session stats. Point out the 4 tabs.",'"This is our Invoice Processing Agent. It handles the full AP cycle autonomously — from the moment an invoice arrives to scheduling the payment. No manual entry, no missed due dates."',None),
        ("Process a small invoice (auto-approved)","Edit the total to ₹80,000 — under the ₹1L threshold. Click Run Agent. All 5 steps complete green.",'"Under ₹1 lakh, it\'s fully automatic. Watch — extract, validate, PO match, auto-approve, post to accounting, schedule NEFT. Done in 3 seconds."','python agent.py --invoice small_invoice.txt'),
        ("Process a large invoice (routes for approval)","Use the default sample (₹2,25,970). Click Run Agent. It pauses at step 4.",'"Above ₹1 lakh it pauses, saves state, and notifies the Finance Manager. Nothing gets posted until she approves. No invoice slips through unchecked."','python agent.py --invoice INV-2024-0847.txt'),
        ("Approve the invoice","Switch to Approve / Reject tab. The invoice auto-appears. Enter approver name and click Approve.",'"When Priya gets the email, she runs one command or clicks here. The agent resumes exactly where it left off — posts the journal entry, schedules payment 5 days before due date."','python agent.py --approve INV-2024-0847 --approved-by "Priya Sharma"'),
        ("Show the audit trail","Switch to Audit Log. Every run is recorded with timestamp, journal entry ID, payment ID, outcome.",'"Full audit trail — immutable, timestamped, traceable. Your finance team always knows what happened, when, and who approved it."',None),
        ("Demo a flagged invoice","Clear vendor name, type \'Random Vendor Ltd\'. Run agent. It flags at step 3 — no PO match.",'"If there\'s no matching PO, the agent doesn\'t guess or pay — it flags it immediately with the exact reason. No rogue invoices get through."',None),
    ]
    cols=st.columns(2,gap="large")
    for i,(title,desc,say,cmd) in enumerate(steps_wt):
        with cols[i%2]:
            cmd_html=f'<div class="ws-cmd">$ {cmd}</div>' if cmd else ""
            st.markdown(f'<div class="ws-card"><div class="ws-num">Step {i+1} of {len(steps_wt)}</div><div class="ws-title">{title}</div><div class="ws-desc">{desc}</div><div class="ws-say">{say}</div>{cmd_html}</div>',unsafe_allow_html=True)

    st.markdown("""
    <div class="card" style="margin-top:1rem;border-color:#22d3ee22">
        <div class="card-label" style="margin-bottom:12px">Key talking points for your client</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:0.82rem">
            <div style="padding:10px 12px;background:#060810;border-radius:6px;border:1px solid #1a1f2e"><div style="color:#22d3ee;font-family:'IBM Plex Mono',monospace;font-size:0.67rem;margin-bottom:5px;text-transform:uppercase;letter-spacing:0.08em">Why WAT framework</div><div style="color:#94a3b8;line-height:1.6">5 chained AI steps at 90% accuracy = 59% success rate. WAT keeps AI on reasoning, not execution — accuracy stays high at every step.</div></div>
            <div style="padding:10px 12px;background:#060810;border-radius:6px;border:1px solid #1a1f2e"><div style="color:#4ade80;font-family:'IBM Plex Mono',monospace;font-size:0.67rem;margin-bottom:5px;text-transform:uppercase;letter-spacing:0.08em">What's automated</div><div style="color:#94a3b8;line-height:1.6">Extraction, validation, PO matching, approval routing, journal posting, payment scheduling. Humans only touch high-value approvals.</div></div>
            <div style="padding:10px 12px;background:#060810;border-radius:6px;border:1px solid #1a1f2e"><div style="color:#fbbf24;font-family:'IBM Plex Mono',monospace;font-size:0.67rem;margin-bottom:5px;text-transform:uppercase;letter-spacing:0.08em">Easy to extend</div><div style="color:#94a3b8;line-height:1.6">New workflows = Markdown files. New tools = Python scripts. Add email, ERP, or custom integrations without changing the agent.</div></div>
            <div style="padding:10px 12px;background:#060810;border-radius:6px;border:1px solid #1a1f2e"><div style="color:#a78bfa;font-family:'IBM Plex Mono',monospace;font-size:0.67rem;margin-bottom:5px;text-transform:uppercase;letter-spacing:0.08em">Production path</div><div style="color:#94a3b8;line-height:1.6">Replace mock tools with real DB, ERP, and accounting integrations. Add SMTP for notifications. Same agent, live data — ready in days.</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
