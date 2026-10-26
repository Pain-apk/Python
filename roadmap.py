import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

FONT_NAME = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(name=FONT_NAME, size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name=FONT_NAME, size=14, bold=True, color="1F4E78")
SUBTITLE_FONT = Font(name=FONT_NAME, size=10, italic=True, color="595959")
NOTE_FONT = Font(name=FONT_NAME, size=9, italic=True, color="7F7F7F")
BODY_FONT = Font(name=FONT_NAME, size=10)
BOLD_BODY = Font(name=FONT_NAME, size=10, bold=True)
INPUT_FONT = Font(name=FONT_NAME, size=10, color="0000FF")
WRAP = Alignment(wrap_text=True, vertical="top", horizontal="left")
WRAP_CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

STAGE_FILLS = ["DDEBF7", "FFF2CC", "E2EFDA", "FCE4D6", "EAD1DC", "D9D2E9"]

wb = openpyxl.Workbook()
wb.remove(wb.active)


def style_header_row(ws, row, ncols, start_col=1):
    for c in range(start_col, start_col + ncols):
        cell = ws.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = WRAP_CENTER
        cell.border = BORDER


def title_block(ws, title, subtitle, ncols, start_row=1):
    ws.cell(row=start_row, column=1, value=title).font = TITLE_FONT
    ws.merge_cells(start_row=start_row, start_column=1, end_row=start_row, end_column=ncols)
    ws.cell(row=start_row + 1, column=1, value=subtitle).font = SUBTITLE_FONT
    ws.merge_cells(start_row=start_row + 1, start_column=1, end_row=start_row + 1, end_column=ncols)
    return start_row + 3


# =========================================================================
# SHEET 0: READ ME
# =========================================================================
ws = wb.create_sheet("Read Me")
ws.sheet_view.showGridLines = False
r = title_block(ws, "High-Performance AI Engineer Roadmap — v2 (Robotics/Embodied-AI Focus)",
                 "Rebuilt from your original master sheet. Same intensity, corrected target.", 6)

notes = [
    ("What changed from v1", [
        "Your original 7-stage plan was an excellent, deeply detailed curriculum for becoming an LLM "
        "systems/inference engineer (RAG, vector DBs, LangGraph agents, CUDA kernels for LLM serving, "
        "FastAPI production APIs).",
        "ROS2, Gazebo/Isaac Sim, embedded Linux, TensorRT and OpenCV appeared only in the aspirational "
        "tracker table at the bottom of Sheet1 — they were never actually scheduled into a single weekly "
        "stage. That's a mismatch against your stated goal: robotics / embodied AI / edge AI, not LLM infra.",
        "This version keeps your existing parallel study habits (Cherno C++, Andrew Ng ML + DL specializations, "
        "HackerRank Python then C++) exactly as you're running them, and re-sequences everything after that "
        "toward CV -> ROS2 -> edge deployment -> simulation -> embodied/VLA foundation models -> internship push.",
        "Generic agent-orchestration content (LangGraph, CrewAI, multi-agent chat systems) is moved to an "
        "optional/post-placement track. It's a real skill, just not one that reads as robotics on a resume.",
    ]),
    ("How to use this workbook", [
        "'Master Roadmap' = stage-level plan across the full timeline (6 stages). Edit dates in blue cells "
        "as your actual pace shifts them.",
        "'Skill Tracker' = the living checklist from your original sheet, corrected on priority and status. "
        "Update the Status column (blue text) as you go; the summary counts recalculate automatically.",
        "'Stage 1 Detail' = week-by-week breakdown for the stage you're in right now — this is the only "
        "stage worth planning at daily/weekly granularity, since later stages will shift as you learn more "
        "about your own pace and about what the IRoC-U project actually needs.",
        "'Internship & Outreach' = the piece your original sheet was missing entirely. Application windows, "
        "target companies, and what needs to be ready before each one.",
    ]),
    ("Assumptions made", [
        "Stage 1 start date set to today (editable — blue cell).",
        "Stage durations follow your original pacing (~25-50 days each) since that's a rhythm you already "
        "validated in v1.",
        "Company/program details (PFN, Sony, Rakuten) are drawn from public program pages as of mid-2026; "
        "verify exact 2027/2028 application windows closer to the date, they shift year to year.",
    ]),
]

row = r
for section_title, bullets in notes:
    ws.cell(row=row, column=1, value=section_title).font = BOLD_BODY
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
    row += 1
    for b in bullets:
        cell = ws.cell(row=row, column=1, value="•  " + b)
        cell.font = BODY_FONT
        cell.alignment = WRAP
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
        ws.row_dimensions[row].height = 30
        row += 1
    row += 1

ws.column_dimensions["A"].width = 130
for col in "BCDEF":
    ws.column_dimensions[col].width = 2

# =========================================================================
# SHEET 1: MASTER ROADMAP (stage-level, 6 stages)
# =========================================================================
ws = wb.create_sheet("Master Roadmap")
ws.sheet_view.showGridLines = False
ncols = 8
r = title_block(ws, "Master Roadmap — Robotics / Embodied AI Track", "Stage-level view. Edit blue cells.", ncols)

headers = ["Stage", "Timeline (edit)", "Subject A: ML/DL & Python",
           "Subject B: C++ Systems & Robotics", "Subject C: CV / ROS2 / Edge",
           "Subject D: Math, DSA & Portfolio", "Key Milestone", "Status (edit)"]
hr = r
for i, h in enumerate(headers, start=1):
    ws.cell(row=hr, column=i, value=h)
style_header_row(ws, hr, ncols)

stages = [
    dict(
        stage="Stage 1\n(In Progress)", timeline="Now — Day 40",
        a="Andrew Ng ML Specialization (complete). "
          "Andrew Ng DL Specialization (start). HackerRank Python daily.",
        b="Cherno C++ series (continue). Pointers, memory layout, OOP, "
          "smart pointers. HackerRank C++ after each concept.",
        c="OpenCV fundamentals applied directly to IRoC-U drone footage — "
          "not tutorials in isolation. Image I/O, filtering, contour/feature basics.",
        d="Linear algebra + calculus for ML (from Ng courses). DSA: arrays, "
          "complexity, linked lists. Push current OpenCV/C++ snippets to GitHub weekly.",
        milestone="Working detection/filter script from IRoC footage, committed "
                  "to a public GitHub repo with a real README.",
        status="In Progress",
    ),
    dict(
        stage="Stage 2", timeline="Day 41 — Day 75",
        a="Finish DL Specialization. Classical ML review (bias/variance, "
          "regularization) tied back to IRoC detection choices.",
        b="Cherno C++ (STL, references vs pointers, RAII). Start Modern C++ "
          "idioms relevant to real-time loops (const-correctness, move semantics).",
        c="OpenCV intermediate: feature matching, optical flow, basic SLAM "
          "concepts. Begin porting one Python CV function to C++.",
        d="DSA: hash maps, trees, stacks/queues. Rewrite/annotate existing "
          "IRoC vibe-coded code now that ML/DL fundamentals support it.",
        milestone="A single CV function (e.g. feature tracking) running in "
                  "both Python and C++, with a written note on why C++ was faster/harder.",
        status="Not Started",
    ),
    dict(
        stage="Stage 3", timeline="Day 76 — Day 130",
        a="PyTorch basics: tensors, autograd, training loops. Apply directly "
          "to a small CV model for the drone (e.g. lightweight object detector).",
        b="C++ real-time patterns: cache-friendly loops, basic multithreading "
          "for sensor/frame pipelines.",
        c="OpenCV advanced: SLAM-adjacent techniques, camera calibration. "
          "Start Embedded Linux basics (terminal fluency, cross-compilation intro).",
        d="DSA: graphs, priority queues (relevant to path planning). "
          "GitHub: publish a documented mini-project, not just code dumps.",
        milestone="A perception module (detection or tracking) running "
                  "on the drone's actual hardware/target platform, even if slow.",
        status="Not Started",
    ),
    dict(
        stage="Stage 4", timeline="Day 131 — Day 175",
        a="Model optimization concepts: quantization, pruning basics — "
          "applied to the Stage 3 perception model, not abstractly.",
        b="C++ tied to ROS2 (ROS2 node lifecycle is C++/Python, not a "
          "pure algorithms skill — budget it as its own systems topic).",
        c="ROS2 fundamentals: nodes, topics, services, launch files. "
          "TensorRT/ONNX Runtime: export and run the Stage 3 model on-edge.",
        d="System design basics for robotics (pub/sub, real-time constraints). "
          "DSA: light — this stage is systems-heavy, not algorithms-heavy.",
        milestone="The Stage 3 perception model wrapped as a ROS2 node, "
                  "publishing detections on a topic, running via TensorRT/ONNX.",
        status="Not Started",
    ),
    dict(
        stage="Stage 5", timeline="Day 176 — Day 220",
        a="Foundation-model/multimodal concepts: how vision-language-action "
          "(VLA) models like OpenVLA/RT-2 map perception+instruction to action. "
          "Read, don't just build — this is the frontier your field is actually moving toward.",
        b="C++ integration layer: connecting ROS2 nodes to the drone's flight "
          "controller / actuation path.",
        c="Gazebo or Isaac Sim: simulate the drone's navigation stack safely "
          "before/alongside real hardware tests. IRoC-U project finalization here.",
        d="DSA: near-zero, this stage is project-integration heavy. "
          "Write the IRoC-U post-mortem doc (architecture + what you'd change).",
        milestone="End-to-end simulated run of the navigation stack in "
                  "Gazebo/Isaac Sim, and a documented, submitted IRoC-U final build.",
        status="Not Started",
    ),
    dict(
        stage="Stage 6", timeline="Day 221 — Day 260",
        a="Interview prep: be able to explain every design choice in the "
          "IRoC project and the perception pipeline from first principles.",
        b="Portfolio polish: clean up C++ code across the repo, add tests "
          "where reasonable, document build steps.",
        c="Optional/background only, do not let this displace core stack: "
          "GenAI agent-orchestration basics (LangChain-style tool use) — useful "
          "breadth, not a target-role requirement.",
        d="DSA: resume interview-pace practice (medium problems, timed). "
          "Finalize GitHub, write 2-3 technical blog posts in English.",
        milestone="Application-ready: public GitHub, IRoC write-up, resume, "
                  "and a rehearsed explanation of the full project stack.",
        status="Not Started",
    ),
]

row = hr + 1
for i, s in enumerate(stages):
    fill = PatternFill("solid", fgColor=STAGE_FILLS[i % len(STAGE_FILLS)])
    vals = [s["stage"], s["timeline"], s["a"], s["b"], s["c"], s["d"], s["milestone"], s["status"]]
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.alignment = WRAP
        cell.border = BORDER
        cell.fill = fill
        cell.font = INPUT_FONT if c in (2, 8) else BODY_FONT
        if c == 1:
            cell.font = Font(name=FONT_NAME, size=10, bold=True)
    ws.row_dimensions[row].height = 110
    row += 1

widths = [14, 16, 30, 28, 30, 26, 32, 14]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = f"A{hr+1}"

# =========================================================================
# SHEET 2: SKILL TRACKER
# =========================================================================
ws = wb.create_sheet("Skill Tracker")
ws.sheet_view.showGridLines = False
ncols = 6
r = title_block(ws, "Skill Tracker", "Update Status (blue) as you progress — the summary below recalculates.", ncols)

headers = ["Category", "Skill / Requirement", "Status (edit)", "Priority", "Target / Action", "Notes"]
hr = r
for i, h in enumerate(headers, start=1):
    ws.cell(row=hr, column=i, value=h)
style_header_row(ws, hr, ncols)

tracker_rows = [
    ("Core AI/ML", "Machine Learning (Andrew Ng Specialization)", "In Progress", "High",
     "Complete, then move straight into DL Specialization", ""),
    ("Core AI/ML", "Deep Learning (Andrew Ng Specialization)", "Not Started", "High",
     "Sequenced right after ML spec, as you planned", ""),
    ("Core AI/ML", "Vision-Language-Action / multimodal foundation models", "Not Started", "Medium",
     "Reading-level understanding by Stage 5 — this is the real 2026 robotics trend, not generic agentic AI",
     "OpenVLA, RT-2, GR00T are the reference points"),
    ("Core AI/ML", "Generic agent orchestration (LangChain/CrewAI-style)", "Not Started", "Low",
     "Post-placement / background only", "Does not map to robotics roles directly"),
    ("Computer Vision", "OpenCV", "Not Started", "High", "Applied to IRoC footage from Week 1, not standalone tutorials", ""),
    ("Computer Vision", "SLAM / Optical Flow / Feature Matching", "Not Started", "Medium", "Stage 2-3", ""),
    ("Languages", "Python", "In Progress", "High", "HackerRank practice ongoing", ""),
    ("Languages", "Modern C++ (C++11+)", "In Progress", "High", "Cherno series + HackerRank after each concept", ""),
    ("Systems", "ROS2", "Not Started", "High", "Own dedicated block, Stage 4 — do not compress into OpenCV timeline", ""),
    ("Edge Deployment", "TensorRT / ONNX Runtime", "Not Started", "Medium", "Stage 4, applied to your own perception model", ""),
    ("Environment", "Embedded Linux / Ubuntu terminal fluency", "Not Started", "Medium", "Ongoing, reinforced Stage 3-4", ""),
    ("Simulation", "Gazebo / Isaac Sim", "Not Started", "Medium", "Stage 5, tied to IRoC-U finalization", ""),
    ("Software Eng.", "Git & Version Control", "Not Started", "Medium", "Start now — every stage output goes to GitHub", ""),
    ("DSA", "Arrays/Lists/Trees/Graphs (spatial focus)", "In Progress", "High", "Ongoing across all stages", ""),
    ("Soft Skills", "Technical English", "Proficient", "High", "Add: 2-3 written technical posts per stage", ""),
    ("Soft Skills", "Japanese (JLPT)", "Not Started", "Medium", "N3/N2 useful for Sony/Honda tier; not required for Mercari/PayPay/PFN tier",
     "Downgraded from your v1 'High' — English is the harder gate"),
    ("Soft Skills", "Ho-Ren-So communication framework", "Not Started", "Low", "Learn once closer to interviews", ""),
    ("Extras", "B.Tech Degree (Electronics & CS)", "In Progress", "Critical", "On track for mid-2028", ""),
    ("Extras", "IRoC-U 2026 Challenge", "Rounds Cleared", "High", "Document architecture + post-mortem regardless of placement", ""),
    ("Extras", "Public GitHub Repository", "Not Started", "High", "Start Stage 1, not Stage 6", ""),
    ("Extras", "Internship / research experience", "Not Started", "Critical",
     "See 'Internship & Outreach' tab — this was the biggest gap in v1", ""),
]

row = hr + 1
first_data_row = row
for cat, skill, status, prio, target, note in tracker_rows:
    vals = [cat, skill, status, prio, target, note]
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.alignment = WRAP
        cell.border = BORDER
        cell.font = INPUT_FONT if c == 3 else BODY_FONT
    row += 1
last_data_row = row - 1

widths = [16, 34, 16, 10, 44, 34]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = f"A{hr+1}"

# Summary block using formulas (COUNTIF) so it recalculates
srow = row + 2
ws.cell(row=srow, column=1, value="Progress Summary").font = BOLD_BODY
srow += 1
status_labels = ["Not Started", "In Progress", "Rounds Cleared", "Proficient"]
ws.cell(row=srow, column=1, value="Status").font = BOLD_BODY
ws.cell(row=srow, column=2, value="Count").font = BOLD_BODY
for lbl in status_labels:
    srow += 1
    ws.cell(row=srow, column=1, value=lbl).font = BODY_FONT
    formula = f'=COUNTIF(C{first_data_row}:C{last_data_row},"{lbl}")'
    ws.cell(row=srow, column=2, value=formula).font = BODY_FONT
srow += 1
ws.cell(row=srow, column=1, value="Total Skills Tracked").font = BOLD_BODY
ws.cell(row=srow, column=2, value=f"=COUNTA(B{first_data_row}:B{last_data_row})").font = BODY_FONT

# =========================================================================
# SHEET 3: STAGE 1 DETAIL (weekly, actionable now)
# =========================================================================
ws = wb.create_sheet("Stage 1 Detail")
ws.sheet_view.showGridLines = False
ncols = 6
r = title_block(ws, "Stage 1 Detail — Weekly Breakdown",
                 "The only stage worth planning at this granularity — later stages will shift as you learn your real pace.", ncols)

headers = ["Week", "Subject A: ML/DL & Python", "Subject B: C++ (Cherno)",
           "Subject C: OpenCV on IRoC footage", "Subject D: Math & DSA", "Weekly Milestone"]
hr = r
for i, h in enumerate(headers, start=1):
    ws.cell(row=hr, column=i, value=h)
style_header_row(ws, hr, ncols)

weeks = [
    dict(w="Week 1", a="Andrew Ng ML: Supervised learning intro + regression. "
                        "HackerRank Python: 5 easy problems.",
         b="Cherno C++: environment setup, pointers & references (early videos). "
           "HackerRank C++: 3 problems mirroring what you just watched.",
         c="OpenCV setup on your actual dev machine. Load and display IRoC drone "
           "footage frame-by-frame. Basic thresholding/filtering.",
         d="Linear algebra refresh (vectors, matrices) alongside the ML course. "
           "DSA: Big-O notation, array complexity.",
         m="A script that loads real IRoC footage and applies one filter, committed to GitHub."),
    dict(w="Week 2", a="Andrew Ng ML: classification, logistic regression. "
                        "HackerRank Python: 5 easy-medium problems.",
         b="Cherno C++: memory layout, dynamic allocation. HackerRank C++ after "
           "each new concept, same day if possible.",
         c="Contour detection and basic object bounding on IRoC footage.",
         d="DSA: linked lists (implement once, understand the pointer mechanics "
           "since it connects directly to what Cherno is teaching).",
         m="Bounding-box output on a sample IRoC frame, with a short note on false positives."),
    dict(w="Week 3", a="Andrew Ng ML: regularization, bias/variance. "
                        "HackerRank Python: continue.",
         b="Cherno C++: classes, constructors/destructors, intro STL. "
           "HackerRank C++: continue pairing with new concepts.",
         c="Feature matching basics (ORB/SIFT-style). Compare against your "
           "existing vibe-coded IRoC detection logic — note what you'd change now that you understand why it works.",
         d="DSA: stacks & queues. Revisit one IRoC algorithm decision with your new ML fundamentals.",
         m="A written comparison: old vibe-coded approach vs. current understanding, 1 page in the repo README."),
    dict(w="Week 4", a="Andrew Ng ML: wrap-up + start DL Specialization Course 1 "
                        "(neural network basics). HackerRank Python: continue.",
         b="Cherno C++: smart pointers intro. HackerRank C++: continue.",
         c="Consolidate Stage 1 CV work into one clean script; document setup steps for anyone re-running it.",
         d="DSA: 5 array/string problems on HackerRank/LeetCode-equivalent. Stage 1 review.",
         m="Stage 1 GitHub repo is public, has a real README, and runs end-to-end on a fresh clone."),
]

row = hr + 1
for i, wdict in enumerate(weeks):
    fill = PatternFill("solid", fgColor=STAGE_FILLS[i % len(STAGE_FILLS)])
    vals = [wdict["w"], wdict["a"], wdict["b"], wdict["c"], wdict["d"], wdict["m"]]
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.alignment = WRAP
        cell.border = BORDER
        cell.fill = fill
        cell.font = BOLD_BODY if c == 1 else BODY_FONT
    ws.row_dimensions[row].height = 95
    row += 1

widths = [10, 32, 30, 32, 28, 36]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = f"A{hr+1}"

# =========================================================================
# SHEET 4: INTERNSHIP & OUTREACH
# =========================================================================
ws = wb.create_sheet("Internship & Outreach")
ws.sheet_view.showGridLines = False
ncols = 6
r = title_block(ws, "Internship & Outreach Calendar",
                 "This was the biggest gap in v1 — zero time was allocated to actually getting in front of anyone.", ncols)

headers = ["Target / Program", "Focus Area", "Typical Application Window", "What You Need Ready",
           "Tied to Roadmap Stage", "Status (edit)"]
hr = r
for i, h in enumerate(headers, start=1):
    ws.cell(row=hr, column=i, value=h)
style_header_row(ws, hr, ncols)

outreach = [
    ("Preferred Networks (PFN) Summer Internship", "Deep learning, CV, robotics, LLM infra",
     "Pre-entry ~Jan, applications open ~late March", "Public GitHub repo, ML/DL fundamentals solid, "
     "CV project to point to", "Ready by Stage 2-3", "Not Started"),
    ("Sony Group Global Internship", "CV, edge AI, robotics-adjacent R&D",
     "Varies — check careers.sony.com each year, generally H1", "Same as above + IRoC-U write-up",
     "Ready by Stage 3-4", "Not Started"),
    ("Rakuten / SoftBank student programs", "General SWE/ML, less robotics-specific",
     "Varies, check each year", "Portfolio + DSA interview readiness", "Ready by Stage 4+", "Not Started"),
    ("Professor / lab research collaboration (India or Japan-linked)", "Research exposure, "
     "possible co-authorship", "Rolling — outreach can start now", "A clear 1-paragraph pitch "
     "of the IRoC-U project and what you want to learn next", "Start Stage 1", "Not Started"),
    ("Woven by Toyota / Sakana AI", "Robotics, embodied AI, foundation models",
     "Varies, check each year", "Strong CV/robotics portfolio, VLA-concept familiarity",
     "Ready by Stage 5", "Not Started"),
]

row = hr + 1
for vals in outreach:
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.alignment = WRAP
        cell.border = BORDER
        cell.font = INPUT_FONT if c == 6 else BODY_FONT
    ws.row_dimensions[row].height = 55
    row += 1

widths = [30, 26, 30, 34, 20, 14]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = f"A{hr+1}"

note_row = row + 2
ws.cell(row=note_row, column=1,
        value="Note: application windows are approximate and drawn from public program pages as of mid-2026 — "
              "verify exact 2027/2028 dates closer to the time.").font = NOTE_FONT
ws.merge_cells(start_row=note_row, start_column=1, end_row=note_row, end_column=6)

wb.save("/mnt/user-data/outputs/High-Performance_AI_Engineer_Roadmap_v2.xlsx")
print("saved")