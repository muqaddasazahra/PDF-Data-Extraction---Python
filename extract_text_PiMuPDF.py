import sys, pathlib, pymupdf, pymupdf4llm
fname = sys.argv[1] 
input_file_for_markdown= sys.argv[2]


with pymupdf.open(fname) as doc:
    text = chr(12).join([page.get_text() for page in doc])
    
pathlib.Path(fname + ".txt").write_bytes(text.encode())

markdown = pymupdf4llm.to_markdown(input_file_for_markdown)
pathlib.Path("input_file_for_markdown"+ ".md").write_bytes(text.encode())
