"""Execute every code cell sequentially in IPython without requiring network sockets."""
from pathlib import Path
import os,sys
import nbformat
from IPython.core.interactiveshell import InteractiveShell
from IPython.utils.io import capture_output

p=Path(sys.argv[1]).resolve()
nb=nbformat.read(p,as_version=4)
shell=InteractiveShell.instance()
shell.enable_gui=lambda gui: None
shell.run_line_magic('matplotlib','inline')
previous=Path.cwd();os.chdir(p.parent)
counter=0
try:
    for i,cell in enumerate(nb.cells):
        if cell.cell_type!='code':continue
        counter+=1
        print('Executing cell',i,cell.source.splitlines()[0][:100],flush=True)
        with capture_output(stdout=True,stderr=True,display=True) as cap:
            result=shell.run_cell(cell.source,store_history=False)
        cell.execution_count=counter;cell.outputs=[]
        if cap.stdout:cell.outputs.append(nbformat.v4.new_output('stream',name='stdout',text=cap.stdout))
        if cap.stderr:cell.outputs.append(nbformat.v4.new_output('stream',name='stderr',text=cap.stderr))
        for rich in cap.outputs:
            cell.outputs.append(nbformat.v4.new_output('display_data',data=rich.data,metadata=rich.metadata))
        if result.error_before_exec or result.error_in_exec:
            nbformat.write(nb,p)
            raise RuntimeError(f'Cell {i} failed: {result.error_before_exec or result.error_in_exec}\n{cap.stdout}\n{cap.stderr}')
        nbformat.write(nb,p)
finally:os.chdir(previous)
nbformat.validate(nb)
print('EXECUTED',counter,'code cells with no errors. Rich outputs:',sum(len(c.get('outputs',[])) for c in nb.cells),flush=True)
