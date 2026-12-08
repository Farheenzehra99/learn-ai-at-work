import zipfile
z = zipfile.ZipFile('step-02-three-deliverables/work/claude/figures.csv')
print(z.read('figures.csv').decode('utf-8'))
