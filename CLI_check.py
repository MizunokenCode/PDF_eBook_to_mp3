import sys

def CLI_check()-> tuple[str:str]: # outputs first the source than the output
    
    if len(sys.argv) < 2:
        print("how to use the script: python 'main.py' 'path/to/input/pdf' 'path/to/output_dir/' output deafault is 'result' in the project root")
        sys.exit(1)

    elif len(sys.argv) >= 3:
        output = sys.argv[2]
        source =sys.argv[1]

    else:
        source=sys.argv[1]
        output= "results"
    return source, output