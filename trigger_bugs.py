import argparse
import glob
import json
import os
import re
import subprocess
from build_contemporary_compiler import download_sources
from pathlib import Path


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("bugs_path", type=Path)
  parser.add_argument("compilers_path", type=Path)
  parser.add_argument("--test-O3", dest='test_O3', action='store_true', default=False)
  args = parser.parse_args()

  result = {}
 
  num_repro = 0
  num_reg = 0
  count = 0
  regs = []
  for bug_trigger in glob.glob(str(args.bugs_path / '**' / 'bug-report-trigger.sh'), recursive=True):
    count += 1
    bug_number = os.path.dirname(bug_trigger)
    print(f"{bug_number}:")
    
    result[bug_number] = {} 
    result[bug_number]["compiler_versions"] = []
    reproducable = False
    regression = False

    absolute_compilers_path = (args.compilers_path / '**' / 'bin').absolute()
    for index, compiler_path in enumerate(sorted(glob.glob(str(absolute_compilers_path)))):
      # Check if the bugs is triggered with the current compiler version
      test_command = f'COMPILER_DIR={compiler_path} {os.path.dirname(bug_trigger)}/' 
      test_command += 'optimization-level-trigger.sh -O0 -O3' if args.test_O3 else 'bug-report-trigger.sh'
      p = subprocess.run(test_command, shell=True)

      # Extract compiler version
      compiler_version_pattern = r"clang\+llvm-(\d+\.\d+(\.\d+)?)"
      match = re.search(compiler_version_pattern, compiler_path)
      if match:
        compiler_version = match.group(1)

      # Update json output
      result[bug_number]["compiler_versions"].append({"version": compiler_version, "return_code": p.returncode})
      if not reproducable and p.returncode == 1:
        reproducable = True
        num_repro += 1
        if index > 0:
          regression = True
          num_reg += 1
          regs.append(bug_number)
        
      print(f"  {compiler_path}: {p.returncode}")
    
    result[bug_number]["reproducable"] = reproducable
    result[bug_number]["regression"] = regression

    #if not reproducable:
      # Build contemporary compiler version 
      #download_sources(args.compilers_path, bug_number.split('/', 1)[1])
    

  print(f"repro: {num_repro}/{count}")
  print(f"reg: {num_reg}/{count}")

     
  print("\n".join(regs))
  with open('triggering_versions.json', 'w') as f:
    json.dump(result, f, indent=4)

if __name__ == '__main__':
  main()
