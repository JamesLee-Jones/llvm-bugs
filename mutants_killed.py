import argparse
import glob
import json
import os
import subprocess
from pathlib import Path


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("bugs_path", type=Path)
  parser.add_argument("work_dir", type=Path)
  parser.add_argument("compiler_version", type=Path, nargs='+')
  args = parser.parse_args()

  result = {}
 
  for bug_trigger in glob.glob(str(args.bugs_path / '**' / 'trigger.sh'), recursive=True):
    bug_number = os.path.dirname(bug_trigger)
    print(bug_number)
    
    result[bug_number] = []
    last_bug_trigger = 0

    i = 0
    for compiler in sorted(args.compiler_version):
      p = subprocess.run(f'CC={compiler} {bug_trigger}', shell=True, check=True)
      
      result[bug_number].append({"compiler": compiler, "return_code": p.returncode})
    
      if p.returncode: 
        last_bug_trigger = i

      i += 1

    #for j in range(0, last_bug_trigger+1):
      


if __name__ == '__main__':
  main()
