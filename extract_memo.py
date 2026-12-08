import docx
doc = docx.Document('step-02-three-deliverables/work/claude/overdue-memo.docx')
for i, p in enumerate(doc.paragraphs):
    print(f'{i+1}: {p.text}')
