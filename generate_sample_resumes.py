"""
Generate Sample Resumes Script - Indian Candidates
--------------------------------------------------
This script creates a set of realistic, beautifully structured sample resumes
for Indian candidates in TXT, PDF, and DOCX formats inside a './resumes' folder.
It automatically cleans up any pre-existing resumes in that folder.
"""

import os
from pathlib import Path

# Document generation libraries
import docx
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


def create_resumes_directory(dir_name: str = "resumes") -> Path:
    resumes_dir = Path(dir_name)
    resumes_dir.mkdir(exist_ok=True)
    
    # Clear out any pre-existing resumes to ensure a clean slate of Indian profiles
    for item in resumes_dir.glob("*"):
        if item.is_file() and item.name.startswith("resume_"):
            try:
                item.unlink()
            except OSError:
                pass
                
    print(f"Directory ready and cleaned: {resumes_dir.absolute()}")
    return resumes_dir


def create_txt_resume(filepath: Path, name: str, role: str, content: str):
    """Write standard text-based resume."""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"=== RESUME: {name.upper()} ===\n")
        f.write(f"Role: {role}\n\n")
        f.write(content)
    print(f"Created TXT Resume: {filepath.name}")


def create_docx_resume(filepath: Path, name: str, role: str, sections: dict):
    """Write standard MS Word-based resume using python-docx."""
    doc = docx.Document()
    
    # Header
    title = doc.add_paragraph()
    run = title.add_run(name)
    run.bold = True
    run.font.size = docx.shared.Pt(24)
    
    subtitle = doc.add_paragraph()
    run_sub = subtitle.add_run(role)
    run_sub.italic = True
    run_sub.font.size = docx.shared.Pt(14)
    
    doc.add_paragraph("=" * 40)
    
    # Sections (Summary, Skills, Experience)
    for sec_title, sec_content in sections.items():
        h = doc.add_paragraph()
        r_h = h.add_run(sec_title)
        r_h.bold = True
        r_h.font.size = docx.shared.Pt(14)
        
        if isinstance(sec_content, list):
            for item in sec_content:
                doc.add_paragraph(item, style='List Bullet')
        else:
            doc.add_paragraph(sec_content)
            
        doc.add_paragraph() # Spacer
        
    doc.save(filepath)
    print(f"Created DOCX Resume: {filepath.name}")


def create_pdf_resume(filepath: Path, name: str, role: str, sections: dict):
    """Write a standard PDF-based resume using reportlab."""
    doc = SimpleDocTemplate(str(filepath), pagesize=letter,
                            rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54)
    story = []
    styles = getSampleStyleSheet()
    
    # Define custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        leading=28,
        spaceAfter=6
    )
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontSize=14,
        leading=18,
        textColor='#555555',
        spaceAfter=15
    )
    section_heading_style = ParagraphStyle(
        'SectionHeadingStyle',
        parent=styles['Heading2'],
        fontSize=14,
        leading=18,
        spaceBefore=10,
        spaceAfter=6,
        textColor='#1a365d'
    )
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        spaceAfter=8
    )
    
    # Add Header
    story.append(Paragraph(name, title_style))
    story.append(Paragraph(role, subtitle_style))
    story.append(Spacer(1, 10))
    
    # Add Sections
    for sec_title, sec_content in sections.items():
        story.append(Paragraph(sec_title, section_heading_style))
        if isinstance(sec_content, list):
            for item in sec_content:
                story.append(Paragraph(f"&bull; {item}", body_style))
        else:
            story.append(Paragraph(sec_content, body_style))
        story.append(Spacer(1, 10))
        
    doc.build(story)
    print(f"Created PDF Resume: {filepath.name}")


def main():
    resumes_dir = create_resumes_directory()

    # Resume 1: Aarav Sharma (PDF)
    create_pdf_resume(
        resumes_dir / "resume_aarav_sharma.pdf",
        "Aarav Sharma",
        "Senior Software Engineer",
        {
            "Professional Summary": "Dynamic and results-driven Software Engineer with 6+ years of experience in Bengaluru's tech ecosystem designing highly scalable web applications. Passionate about automated testing, cloud architectures, and developer operations.",
            "Technical Skills": [
                "Languages: Python, JavaScript, TypeScript, HTML5, CSS3, SQL",
                "Frameworks: Django, FastAPI, React, Next.js, Node.js",
                "Cloud & DevOps: AWS (S3, EC2, RDS), Docker, GitHub Actions, CI/CD",
                "Databases: PostgreSQL, Redis, MongoDB"
            ],
            "Professional Experience": [
                "Senior Software Engineer at TechGlobal India, Bengaluru (2023 - Present): Led migration of legacy monolith to FastAPI microservices. Optimized database queries, reducing response times by 35%.",
                "Software Engineer at DevBuilders Bengaluru (2020 - 2023): Designed robust React frontends. Implemented end-to-end testing, improving code coverage to 92%."
            ]
        }
    )

    # Resume 2: Priya Patel (DOCX)
    create_docx_resume(
        resumes_dir / "resume_priya_patel.docx",
        "Priya Patel",
        "Lead Data Scientist",
        {
            "Professional Summary": "Inquisitive and analytical Data Scientist based in Mumbai with 5 years of industry experience leveraging machine learning and statistical modeling to solve complex business problems. Proven track record of developing predictive models that drive conversion and operations scaling.",
            "Core Expertise": [
                "Machine Learning: Random Forests, XGBoost, Neural Networks, NLP",
                "Analytics & Programming: Python, R, SQL, Pandas, NumPy, Scikit-Learn",
                "Data Visualization: Tableau, Matplotlib, Seaborn",
                "Infrastructure: Snowflake, Spark, AWS SageMaker"
            ],
            "Work History": [
                "Lead Data Scientist at MarketInsights Mumbai (2022 - Present): Formulated a customer churn prediction model with 89% accuracy. Mentored a team of 3 junior analysts.",
                "Data Analyst at RetailDynamics Pune (2020 - 2022): Designed and analyzed interactive dashboard environments. Structured warehouse ETL pipelines utilizing Spark and SQL."
            ]
        }
    )

    # Resume 3: Rajesh Kumar (TXT)
    create_txt_resume(
        resumes_dir / "resume_rajesh_kumar.txt",
        "Rajesh Kumar",
        "Technical Project Manager",
        """CONTACT INFORMATION
Email: rajesh.kumar@email.com | Phone: +91 98765 43210 | Location: Hyderabad, India

PROFESSIONAL SUMMARY
Certified Project Manager (PMP) with 8 years of experience orchestrating cross-functional software initiatives in Hyderabad. Adept at agile methodology, budget tracking, risk mitigation, and client communications.

CORE COMPETENCIES
- Agile Methodologies (Scrum, Kanban)
- Tools: Jira, Confluence, Trello, MS Project
- Key Soft Skills: Conflict Resolution, Public Speaking, Strategic Negotiation

PROFESSIONAL EXPERIENCE
1. Senior Project Manager at EnterpriseApps Hyderabad (2021 - Present)
   - Directed 4 parallel development streams with combined budgets of INR 1.2 Crores.
   - Boosted sprint velocity by 25% through refined backlog grooming practices.
2. Agile Coach / Project Coordinator at StartupNexus Noida (2018 - 2021)
   - Transitioned engineering division from waterfall to scrum.
   - Organized interactive agile workshops for 40+ staff members.
"""
    )

    # Resume 4: Ananya Sen (PDF)
    create_pdf_resume(
        resumes_dir / "resume_ananya_sen.pdf",
        "Ananya Sen",
        "Frontend Developer",
        {
            "Summary": "Creative and detailed Frontend Engineer with 4 years of experience writing responsive, clean, and accessible user interfaces. Specialized in Pune tech sector React ecosystems and fluid animations.",
            "Technical Skills": [
                "Languages: JavaScript (ES6+), HTML5, CSS3, Sass",
                "Frameworks & Tooling: React, TailwindCSS, Webpack, Vite",
                "Design Tools: Figma, Adobe XD"
            ],
            "Experience": [
                "Frontend Developer at DesignForge Pune (2022 - Present): Created premium responsive sites with TailwindCSS. Collaborated with UI designers to build interactive UI design systems.",
                "Junior Developer at WebCraft Pune (2020 - 2022): Optimized frontend assets, boosting Lighthouse performance scores from 72 to 95."
            ]
        }
    )

    # Resume 5: Amit Singh (DOCX)
    create_docx_resume(
        resumes_dir / "resume_amit_singh.docx",
        "Amit Singh",
        "Systems Administrator",
        {
            "Summary": "Dedicated Systems Administrator based in Gurugram with 7 years of experience maintaining enterprise Linux infrastructure, virtualization hosts, and high-availability cloud configurations.",
            "Key Skills": [
                "Operating Systems: RHEL, Ubuntu Server, Debian, Windows Server",
                "Automation: Ansible, Bash scripting, Python scripting",
                "Networking: TCP/IP, DNS, VPN, Firewalls, Load Balancers"
            ],
            "Work Experience": [
                "Senior SysAdmin at CloudInfrastructure Gurugram (2021 - Present): Maintained a network of 400+ virtualized servers. Developed Python scripts to automate user auditing and log ingestion.",
                "Systems Engineer at NetOps Delhi (2019 - 2021): Configured site-to-site VPN tunnels. Conducted regular security audits and server patching loops."
            ]
        }
    )


if __name__ == "__main__":
    main()
