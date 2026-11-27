"""Build the submission-ready project report PDF."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, PageBreak, NextPageTemplate, Image, Flowable)
from PIL import Image as PILImage

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "Authentication-Failure-and-Account-Lockout-Event-Analysis_Project_Report.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
ASSET_DIR = ROOT / "tmp" / "report-images"
ASSET_DIR.mkdir(parents=True, exist_ok=True)
NAVY = colors.HexColor("#102A43")
BLUE = colors.HexColor("#1677B8")
PALE = colors.HexColor("#EAF3F8")
INK = colors.HexColor("#243447")
MUTED = colors.HexColor("#5B6B7A")
AMBER = colors.HexColor("#FFF3D6")
GREEN = colors.HexColor("#E7F4EC")
RED = colors.HexColor("#FCE8E6")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitleX", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=27, leading=33, textColor=NAVY, alignment=TA_LEFT, spaceAfter=12))
styles.add(ParagraphStyle(name="SubX", parent=styles["Normal"], fontSize=13, leading=19, textColor=MUTED, spaceAfter=8))
styles.add(ParagraphStyle(name="H1X", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=24, textColor=NAVY, spaceBefore=5, spaceAfter=11, keepWithNext=True))
styles.add(ParagraphStyle(name="H2X", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=BLUE, spaceBefore=8, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="BodyX", parent=styles["BodyText"], fontSize=9.5, leading=14, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name="SmallX", parent=styles["BodyText"], fontSize=8, leading=11, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name="CellX", parent=styles["BodyText"], fontSize=8, leading=10.5, textColor=INK))
styles.add(ParagraphStyle(name="CellHeadX", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=colors.white))
styles.add(ParagraphStyle(name="CalloutX", parent=styles["BodyText"], fontSize=9.5, leading=14, textColor=INK, spaceAfter=0))
styles.add(ParagraphStyle(name="CaptionX", parent=styles["BodyText"], fontSize=8.5, leading=12, textColor=MUTED, alignment=TA_CENTER, spaceBefore=5))

def P(text, style="BodyX"):
    return Paragraph(text, styles[style])

def bullets(lines):
    return [P("&#8226;&nbsp;&nbsp;" + line) for line in lines]

def callout(text, bg=PALE):
    t=Table([[P(text,"CalloutX")]], colWidths=[170*mm])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),bg),("BOX",(0,0),(-1,-1),0.5,colors.HexColor("#D2DEE8")),("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),9),("BOTTOMPADDING",(0,0),(-1,-1),9)]))
    return t

def grid(rows, widths, header=True):
    data=[]
    for i,row in enumerate(rows):
        data.append([P(str(x),"CellHeadX" if header and i==0 else "CellX") for x in row])
    t=Table(data,colWidths=widths,repeatRows=1 if header else 0,hAlign="LEFT")
    cmds=[("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#C6D2DD")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]
    if header: cmds += [("BACKGROUND",(0,0),(-1,0),NAVY),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F4F7FA")])]
    t.setStyle(TableStyle(cmds)); return t

class Architecture(Flowable):
    def __init__(self, width=170*mm, height=82*mm): Flowable.__init__(self); self.width=width; self.height=height
    def draw(self):
        c=self.canv; w=self.width; h=self.height
        boxes=[("Windows Security export\nCSV | JSON\nJSONL | EVTX",0.01,0.58),
               ("Parser + normalization\nUTC timestamps\nAccount + source",0.27,0.58),
               ("Detection rules\nFailures per account\nLockout event 4740",0.53,0.58),
               ("Dashboard\nMetrics + timeline\nEvent search",0.77,0.72),
               ("Reports\nNormalized CSV\nHTML report",0.77,0.30)]
        bw=w*0.22; bh=h*0.29
        for label,x,y in boxes:
            xx=w*x; yy=h*y
            c.setFillColor(PALE); c.setStrokeColor(BLUE); c.roundRect(xx,yy,bw,bh,5,fill=1,stroke=1)
            lines=label.split("\n"); c.setFillColor(INK); c.setFont("Helvetica-Bold",7.2)
            top=yy+bh/2+(len(lines)-1)*4.5
            for j,line in enumerate(lines): c.drawCentredString(xx+bw/2,top-j*9,line)
        c.setStrokeColor(BLUE); c.setLineWidth(1.6)
        y=h*(0.58+0.145)
        for x1,x2 in [(w*.23,w*.27),(w*.49,w*.53)]:
            c.line(x1,y,x2,y); c.line(x2-4,y+3,x2,y); c.line(x2-4,y-3,x2,y)
        c.line(w*.75,y,w*.765,y); c.line(w*.765,y,w*.765,h*.865); c.line(w*.765,h*.865,w*.77,h*.865)
        c.line(w*.77,h*.865,w*.77,h*.865)
        c.line(w*.765,h*.865,w*.765,h*.445); c.line(w*.765,h*.445,w*.77,h*.445)
        c.setFillColor(MUTED); c.setFont("Helvetica",8)
        c.drawCentredString(w*.50,h*.18,"Local analyst workflow - detections are review prompts, not verdicts")

def footer(canvas, doc):
    canvas.saveState(); w,h=canvas._pagesize
    if doc.page>1:
        canvas.setStrokeColor(colors.HexColor("#D9E1E8")); canvas.line(20*mm,15*mm,w-20*mm,15*mm)
        canvas.setFont("Helvetica",7.5); canvas.setFillColor(MUTED)
        canvas.drawString(20*mm,10*mm,"HCL Cyber Analyst Training | Project report | Simulated data clearly identified")
        canvas.drawRightString(w-20*mm,10*mm,f"Page {doc.page}")
    canvas.restoreState()

class ReportDoc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=19*mm,bottomMargin=21*mm,title="Authentication-Failure and Account-Lockout Event Analysis",author="Vansh Saxena",subject="HCL Cyber Analyst Training project report")
        frame=Frame(self.leftMargin,self.bottomMargin,self.width,self.height,id="normal",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        wide=landscape(A4)
        wide_frame=Frame(15*mm,18*mm,wide[0]-30*mm,wide[1]-35*mm,id="wide",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="main",frames=frame,onPage=footer),PageTemplate(id="wide",frames=wide_frame,pagesize=wide,onPage=footer)])

def make_report_images():
    for name in ["03_server_ad_ds_actual.jpg","04_server_domain_membership_actual.jpg"]:
        with PILImage.open(ROOT/"screenshots"/name) as im:
            im.crop((125,96,948,682)).save(ASSET_DIR/(Path(name).stem+"_trim.jpg"),quality=95)
    with PILImage.open(ROOT/"screenshots"/"03_server_ad_ds_actual.jpg") as im:
        im.crop((316,238,918,310)).save(ASSET_DIR/"ad_ds_online_detail.jpg",quality=95)
    with PILImage.open(ROOT/"screenshots"/"04_server_domain_membership_actual.jpg") as im:
        im.crop((316,168,918,432)).save(ASSET_DIR/"domain_properties_detail.jpg",quality=95)
    name="05_client_desktop_actual.jpg"
    with PILImage.open(ROOT/"screenshots"/name) as im:
        im.crop((115,70,946,696)).save(ASSET_DIR/(Path(name).stem+"_trim.jpg"),quality=95)
    with PILImage.open(ROOT/"screenshots"/"01_dashboard_upload_verified.png") as im:
        im.crop((0,0,327,350)).save(ASSET_DIR/"dashboard_upload_detail.png")
        im.crop((0,350,327,690)).save(ASSET_DIR/"dashboard_settings_detail.png")
        im.crop((410,0,1810,615)).save(ASSET_DIR/"dashboard_chart_detail.png")
        im.crop((410,640,1105,824)).save(ASSET_DIR/"dashboard_accounts_detail.png")
        im.crop((1115,640,1815,824)).save(ASSET_DIR/"dashboard_sources_detail.png")

def image_fit(path, max_w, max_h):
    img=Image(str(path)); scale=min(max_w/img.imageWidth,max_h/img.imageHeight)
    img.drawWidth=img.imageWidth*scale; img.drawHeight=img.imageHeight*scale
    return img

story=[]
# Cover
story += [Spacer(1,22*mm), P("HCL CYBER ANALYST TRAINING", "SubX"), Spacer(1,13*mm), P("Authentication-Failure and Account-Lockout Event Analysis","CoverTitleX"), P("Project capabilities, sample workflows, implementation and lab evidence","SubX"), Spacer(1,10*mm), callout("A practical SOC-style workflow for importing Windows authentication events, highlighting explainable patterns, and preparing an analyst review report."), Spacer(1,20*mm)]
story += [P("Prepared by","H2X"),P("Vansh Saxena","BodyX"),P("Project report | 28 November 2026","BodyX"),Spacer(1,32*mm),P("Evidence note","H2X"),P("Bundled CSV scenarios are labelled simulated training data. The included VM screenshots document server setup only. The client domain join, collection of real Windows authentication exports, and validation against real log data are still pending.","BodyX"),PageBreak()]

story += [P("1. Executive summary","H1X"),P("This project is a local Python and Streamlit investigation tool for Windows Security authentication events. It accepts several export formats, normalizes useful fields, summarizes successful and failed logons, and flags repeated failures or account lockouts using transparent, configurable rules. Analysts can inspect events and download normalized CSV and HTML reports."),P("The project is usable for demonstrations with its three upload-ready scenario CSV files. The user has uploaded sample files and confirmed that the workflow works. Automated validation previously recorded 11 passing tests. The virtual lab has a Windows Server 2022 server promoted as hcllab.test, but the Windows client is not yet joined and the application has not yet analyzed an actual Windows event export."),callout("Interpretation boundary: simulated dashboard findings demonstrate application behavior. They are not security findings from the Windows lab.",AMBER),P("Project objectives","H2X")]+bullets(["Import authentication records from CSV, JSON, JSON Lines, or EVTX (EVTX requires the optional python-evtx package).","Normalize event identifiers, timestamps, account names, source values, logon type, computer, message, and record ID.","Count successes, failures, and lockouts; inspect a timeline, affected accounts, and observed sources.","Highlight repeated failures and event 4740 lockouts as review alerts, with configurable threshold and time window.","Search and filter normalized events and alerts, then export CSV and HTML investigation outputs.","Support repeatable practice using clearly labelled simulated sample datasets."])

story += [P("2. What the project can do","H1X"),grid([["Capability","What it provides"],["Input","CSV, JSON, JSONL/NDJSON and optional EVTX. CSV collected by the provided PowerShell script retains original event XML."],["Normalization","Common fields are mapped to a stable schema; timestamps are normalized to UTC; unrecognized or missing values are retained as Unknown."],["Summary","Total, successful, failed, lockout and alert counts, plus top accounts/sources and a date-based timeline."],["Investigation","Severity/account/source alert filtering, free-text event search, tabular event inspection, and selected record detail."],["Detection","Sliding-window failures by account and direct 4740 lockout alerts. Rules are readable and thresholds are configurable."],["Export","Download normalized events as CSV and an analyst-focused HTML report; CLI can write both to reports/."],["Safety and context","Sample inputs are explicitly simulated. Alerts say to review context and do not determine malicious intent."]],[34*mm,136*mm]),P("Typical analyst workflow","H2X"),Architecture(),P("Inputs flow through parsing and normalization to rules; results are presented in the local dashboard and downloadable reports. The dashboard can run locally with <font name='Courier'>streamlit run app/dashboard.py</font>.","SmallX")]

story += [P("3. Detection logic and event scope","H1X"),grid([["Event ID","Meaning in this project","Treatment"],["4624","Successful logon","Counted and shown as context."],["4625","Failed logon","Included in repeated-failure detection."],["4771","Kerberos pre-authentication failure","Included in repeated-failure detection."],["4776","NTLM credential validation failure","Included in repeated-failure detection."],["4740","Account locked out","Each event creates a Medium review alert."]],[22*mm,73*mm,75*mm]),Spacer(1,4*mm),P("Default repeated-failure rule","H2X"),P("Group 4625, 4771, and 4776 records by account and evaluate a sliding time window. At five failures in ten minutes (the defaults), the application emits a Medium alert; ten or more failures in the window are High. The dashboard allows a threshold from 2 to 100 and a window from 1 to 1,440 minutes. A threshold alert is a triage prompt: mistyped passwords, stale services, or other benign causes can produce similar patterns."),P("Known detection boundaries","H2X")]+bullets(["Rules do not infer actor intent, establish compromise, or replace investigation.","The current rule does not correlate failures across many accounts as a password-spray finding.","Event versions, audit policy, clock skew, and collector scope affect field completeness.","Missing sources are common in Windows events; a value of Unknown should not be treated as a reliable source identity."])

story += [P("4. Upload-ready scenario files","H1X"),P("The three CSV files in data/sample/ are small, deliberately different training scenarios. In the dashboard sidebar, download a scenario, then select that downloaded CSV in the upload control. Compare the counts and alerts after each upload. The checked simulated-sample option is separate from uploaded-file analysis; the dashboard disables that sample option while an upload is selected."),grid([["File","What it demonstrates","Expected outcome at defaults"],["normal_activity.csv","Mostly successful logons and a single failure.","5 events; 4 successes; 1 failure; no alert."],["repeated_failures.csv","A single account reaches the failure threshold inside the configured window.","6 events; 5 failures; one repeated-failure review alert."],["account_lockouts.csv","Repeated failures and explicit account lockout events.","6 events; 4 failures; 2 lockout alerts."]],[44*mm,62*mm,64*mm]),Spacer(1,4*mm),callout("These records are synthetic and labelled SIMULATED in their dataset field. Do not submit their results as evidence of activity from SRV1 or the Windows client.",AMBER),P("What to compare","H2X")]+bullets(["The headline event counts change with the selected dataset.","Repeated-failure scenarios should show the corresponding threshold alert; normal activity should not.","Lockout scenarios show 4740-derived alerts separately from the repeated-failure rule.","Use the event search and alert filters to see which account, source, timestamp, and event IDs contribute.","Download normalized CSV or HTML report to retain the result of that specific run."])

story += [P("5. Running the application","H1X"),P("From the project root on Windows, create a Python environment, install requirements, and run Streamlit. These commands are in README.md and docs/Installation_Guide.md."),grid([["Step","Command / action"],["Install","py -3.12 -m venv .venv then .\\.venv\\Scripts\\Activate.ps1"],["Dependencies","python -m pip install -r requirements.txt"],["Start dashboard","streamlit run app/dashboard.py"],["Upload","Choose CSV, JSON, JSONL/NDJSON or EVTX from the sidebar. For practice, download one of the three scenario CSVs first."],["Tune","Set the per-account failure threshold and window in the sidebar."],["Review","Inspect metrics, timeline, top accounts and sources, alerts, and searchable normalized records."],["Export","Use the normalized CSV and HTML report download controls."]],[35*mm,135*mm]),P("Command-line analysis","H2X"),P("The CLI accepts the same input types as the parser. Example: <font name='Courier'>python -m app.analyzer data/sample/auth_events.json --threshold 5 --window 10 --out reports</font>. It writes normalized_events.csv and investigation_report.html to the chosen output directory and prints a one-line count summary."),P("Project map","H2X"),grid([["Path","Purpose"],["app/event_parser.py","Read and normalize supported event exports."],["app/detection_rules.py","Apply threshold and lockout rules; calculate statistics."],["app/dashboard.py","Streamlit dashboard, upload/download controls and event review."],["app/analyzer.py","Command-line analysis entry point."],["app/report_generator.py","Normalized CSV and HTML report generation."],["scripts/","PowerShell collection and environment/lab helper scripts."],["data/sample/","Three upload scenarios and a simulated JSON training sample."],["tests/ and docs/","Automated tests, user/setup instructions, architecture, evidence and troubleshooting notes."]],[45*mm,125*mm])]

story += [P("6. Verification and observed results","H1X"),grid([["Validation","Recorded result","Evidence boundary"],["Automated unit suite","11 tests passed.","Covers parsing, normalization, filters, threshold/window, lockouts, statistics, and report output. These are software tests, not live Windows telemetry."],["User dashboard upload check","User uploaded sample files and confirmed processing worked.","This confirms the sample-file upload workflow."],["CLI training sample","8 events: 1 success, 6 failures, 1 lockout, 2 review alerts.","The input was labelled simulated training data."],["Python compile check","Passed.","Compilation check only."],["Real log export analysis","Not yet completed.","No actual Windows authentication export has been collected and analyzed."]],[37*mm,57*mm,76*mm]),Spacer(1,5*mm),P("Current project status","H2X"),P("The software and sample-data demonstration are complete. The actual Windows lab integration remains incomplete. SRV1 is promoted to hcllab.test; the client still reports WORKGROUP. The attempted join could not contact a domain controller, and the user-reported DNS lookup to 192.168.10.10 timed out or could not find hcllab.test. The client should be configured to use SRV1 as DNS and resolution verified before trying the join again."),callout("Do not describe the current simulated alerts as real attacks or claim the client is domain-joined. The VM screenshots in this report show server setup and a local client desktop only.",AMBER)]

story += [P("7. Lab design and next validation step","H1X"),
          grid([["Component","Observed setup"],
                ["Virtual network","VirtualBox Internal Network named LabNet."],
                ["Server","SRV1 / Server1, Windows Server 2022 Standard Evaluation, 192.168.10.10."],
                ["Directory services","AD DS and DNS roles installed; SRV1 promoted to hcllab.test."],
                ["Client","Windows 10 guest; user is signed in locally; still reports WORKGROUP."],
                ["Evidence so far","Server Manager, AD DS server list, server domain setting, client desktop screenshots."],
                ["Missing evidence","Successful DNS resolution and client join; real Security event export; real export analysis and dashboard screenshot."]],
               [40*mm,130*mm]), P("Recommended next steps","H2X")]
next_steps = ["On the client, set an unused static IP on the isolated subnet and set preferred DNS to 192.168.10.10; keep the gateway blank unless the lab is intentionally routed.",
              "Verify hcllab.test resolves from the client and confirm the domain controller locator can find SRV1.",
              "Join the client to hcllab.test using authorized credentials entered directly in the VM, then restart and verify domain membership.",
              "Use only a disposable lab account and bounded, authorized test activity. Ensure relevant auditing is enabled.",
              "Export a short Security log time range with scripts/export_security_logs.ps1, preserve the source EVTX if required, and upload the resulting export.",
              "Compare real exported events to the raw event context and validate alert explanations before reporting findings."]
story += [P(f"{i+1}. {x}") for i,x in enumerate(next_steps)]

make_report_images()
story += [P("8. Screenshots and evidence","H1X"),P("The dashboard image was supplied by the project owner after uploading a bundled training CSV. Its findings are simulated. The remaining images are genuine VirtualBox captures documenting server setup and the client desktop; they do not show real event analysis or a completed client domain join."),grid([["Capture","What it documents","Evidence boundary"],["Dashboard upload","Uploaded training CSV and analysis overview.","Simulated records only."],["SRV1 AD DS and domain","Server role view and hcllab.test configuration.","Does not prove client join."],["Windows client","Client desktop at local sign-in.","Still not joined; real logs not analyzed."]],[38*mm,70*mm,62*mm]),NextPageTemplate("wide"),PageBreak(),P("Application screenshot: uploaded sample analysis","H1X"),P("Uploaded training_simulated_events.csv; displayed counts and account/source values come from simulated training records.","SmallX")]
story.append(image_fit(ROOT/"screenshots"/"01_dashboard_upload_verified.png",265*mm,119*mm))
story += [P("Figure 1. Streamlit dashboard after the simulated CSV was selected. The capture shows summary metrics, authentication timeline, affected accounts, and observed sources.","CaptionX"),Spacer(1,2*mm),grid([["Total events","Successful","Failed","Lockouts","Review alerts"],["8","1","6","1","2"]],[53*mm]*5),P("Owner-supplied capture from the project demonstration. Findings shown are simulated, not from the Windows VMs.","SmallX"),PageBreak(),P("Dashboard upload controls: close-up","H1X"),P("Enlarged crops make the selected file and sidebar settings easier to read.","SmallX")]
left=image_fit(ASSET_DIR/"dashboard_upload_detail.png",129*mm,130*mm)
right=image_fit(ASSET_DIR/"dashboard_settings_detail.png",129*mm,130*mm)
details=Table([[left,right],[P("Figure 2. Uploaded training CSV and sample controls.","CaptionX"),P("Figure 3. Scenario download, failure threshold, and time window.","CaptionX")]],colWidths=[132*mm,132*mm],hAlign="LEFT")
details.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
story += [details,P("The screenshot shows the dashboard version at the time of the project demonstration. The file and simulated training option are visible together in that capture.","SmallX"),PageBreak(),P("Dashboard results: enlarged details","H1X"),P("The chart and table crops come from the same simulated-data capture.","SmallX"),image_fit(ASSET_DIR/"dashboard_chart_detail.png",265*mm,118*mm),P("Figure 4. Summary metrics and authentication timeline.","CaptionX")]
acct=image_fit(ASSET_DIR/"dashboard_accounts_detail.png",129*mm,38*mm)
sources=image_fit(ASSET_DIR/"dashboard_sources_detail.png",129*mm,38*mm)
story += [PageBreak(),P("Account and source details","H1X"),P("These zoomed crops show the two dashboard tables. All values shown are from the simulated CSV capture.","SmallX"),Table([[acct,sources],[P("Figure 5. Most affected accounts.","CaptionX"),P("Figure 6. Observed sources.","CaptionX")]],colWidths=[132*mm,132*mm],style=TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)])),Spacer(1,3*mm),grid([["Dashboard item","Simulated values in the capture"],["Most affected accounts","lab-user1: 7 events; lab-user2: 1 event."],["Observed sources","192.168.56.20: 6 events; LAB-CLIENT: 2 events."]],[55*mm,209*mm]),P("These account and source totals are demonstration data, not evidence of activity on the lab machines.","SmallX"),PageBreak(),NextPageTemplate("main")]
vm_screens=[("03_server_ad_ds_actual.jpg","SRV1 AD DS server view","Figure 7. Server Manager shows SRV1 online in the AD DS server list; this does not show a client join or event analysis.","This confirms the directory-services role view; it does not show a client join or event analysis.","ad_ds_online_detail.jpg","Detail: SRV1 appears online in the AD DS server list."),
            ("04_server_domain_membership_actual.jpg","SRV1 domain configuration","Figure 8. SRV1 Local Server properties show hcllab.test and the server address.","Server promotion succeeded. The client needs working DNS resolution before it can join.","domain_properties_detail.jpg","Detail: server properties show the domain and network configuration."),
            ("05_client_desktop_actual.jpg","Windows client guest","Figure 9. Windows client desktop at local sign-in.","This image documents the client VM only; it does not show successful domain membership.",None,None)]
for i,(filename,title,caption,note,detail,detail_caption) in enumerate(vm_screens):
    if i:
        story.append(PageBreak())
    story += [P(title,"H1X"),image_fit(ASSET_DIR/(Path(filename).stem+"_trim.jpg"),170*mm,130*mm),P(caption,"CaptionX")]
    if detail:
        detail_height=70*mm if detail=="domain_properties_detail.jpg" else 28*mm
        story += [Spacer(1,2*mm),image_fit(ASSET_DIR/detail,170*mm,detail_height),P(detail_caption,"CaptionX")]
    if i:
        story += [Spacer(1,3*mm),callout(note,AMBER)]
story += [PageBreak(),NextPageTemplate("main"),P("9. Limitations, safe use and conclusion","H1X"),P("This is a compact training analyzer, not a SIEM or forensic evidence-management system. It does not preserve cryptographic chain of custody, correlate identity-provider or endpoint data, or infer an attacker's intent. Its thresholds require tuning to the environment. Real event fields depend on Windows event versions, audit policy, and collection method."),P("Authentication telemetry can contain personal or sensitive operational data. Store and share exports and generated reports only through approved channels, keep raw exports out of source control, and use disposable accounts for lab activity. Never put guest or domain passwords into the repository or report."),P("Conclusion","H2X"),P("The project provides a working import, triage, and reporting workflow with distinct uploadable sample scenarios. The user has verified file upload and sample processing. Its software demonstration is complete; the live Windows validation milestone is not. To complete that milestone, resolve client-to-domain DNS, join the client, collect an authorized Windows Security export, and analyze that real export separately from the synthetic scenarios."),P("Project documentation","H2X"),P("README.md; PROJECT_STATUS.md; docs/Project_Report.md; docs/Architecture.md; docs/User_Guide.md; docs/Installation_Guide.md; docs/Testing.md; docs/Troubleshooting.md; docs/Screenshot_Evidence.md."),P("Technical references","H2X"),P("Microsoft Learn: Audit Logon; Audit Account Lockout; Event 4625; Event 4740. Oracle VirtualBox User Manual. Links are maintained in docs/Project_Report.md.","SmallX")]
story += [P("Deliverables status","H2X"),grid([["Area","Current result","Status"],["Application","Imports, detection rules, dashboard, CSV/HTML export, three practice scenarios.","Ready"],["Software checks","11 tests recorded as passing; owner confirmed sample uploads work.","Verified"],["Live Windows validation","Client DNS and domain join plus real Security event export and analysis.","Pending"]],[42*mm,98*mm,30*mm])]

doc=ReportDoc(OUT); doc.build(story)
print(OUT)
