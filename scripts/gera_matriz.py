import xml.etree.ElementTree as ET
import os

def gerar_matriz():
    report_file = 'report.xml'
    
    print("# Matriz de Rastreabilidade (Automatizada)\n")
    print("| Test Case (Pytest) | Status | Tempo (s) |")
    print("|--------------------|--------|-----------|")
    
    if not os.path.exists(report_file):
        print(f"| Erro | Arquivo {report_file} não encontrado | - |")
        return

    tree = ET.parse(report_file)
    root = tree.getroot()

    for testcase in root.iter('testcase'):
        name = testcase.get('name')
        time = testcase.get('time')
        
        status = '✅ Pass'
        for child in testcase:
            if child.tag == 'failure':
                status = '❌ Fail'
            elif child.tag == 'error':
                status = '⚠️ Error'
            elif child.tag == 'skipped':
                status = '⏭️ Skipped'
                
        print(f"| {name} | {status} | {time} |")

if __name__ == '__main__':
    gerar_matriz()
