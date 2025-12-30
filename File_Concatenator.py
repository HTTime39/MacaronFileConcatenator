import sys
from glob import glob
from natsort import natsorted

# Reading input arguments and settings defaults
if (2 <= len(sys.argv)):
  # Displaying help information
  if (sys.argv[1].lower() == "help"):
    print("This script reads the current directory for files of the specified type and concatinates them into an output file. You can pass the following arguments to the program to modify its behaviour:\n\n1: file type (.txt .md .csv)\n2: output name\n\nIf no parameters are passed, the script defaults to '.md' and 'output' as the arguments.")
    sys.exit()

  fileType = sys.argv[1]
else:
  fileType = ".md"

if (3 <= len(sys.argv)):
  outputName = sys.argv[2] + fileType
else:
  outputName = f"output{fileType}"

# Reading names of input files from current directory
inputFiles = glob(f"*{fileType}")
if (outputName in inputFiles):
  inputFiles.remove(outputName)
inputFiles = natsorted(inputFiles)

# Writing contents of input files to output file
with open(outputName, "w") as output:
  for fileName in inputFiles:
    with open(fileName, "r") as file:
      print(f"Reading {fileName}...")
      output.write(file.read().rstrip())
      if (fileName != inputFiles[-1]):
        output.write("\n\n")

print(f"{outputName} complete")