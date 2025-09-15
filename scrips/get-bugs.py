import os
import subprocess
import argparse
import json
import re
from datetime import datetime
from pathlib import Path

pr_re = r"PR\s?[^/]*/?[0-9]+"


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("repo_path", type=Path)
  parser.add_argument("test_dir", type=Path)
  parser.add_argument("output_dir", type=Path)
  args = parser.parse_args()
  
  
  # Get a list of commits in args.test_dir that contain "PR <id>" or "PR <component>/<id>
  commits = subprocess.check_output(['git', 'log', '-E', '--grep', pr_re, "--pretty=format:%H|%ad|%B<END>", "--date=iso", f"{args.test_dir}"], cwd=args.repo_path).decode('utf-8').split("<END>\n")
  commit_data = []

  # If not matching commits are found, abort.
  if len(commits) <= 1:
    print ("No matching commits found.")
    return


  files_seen = set()
  pr_pattern = re.compile(pr_re)
  
  for commit_info in commits:
    # Split the formatted message into it's consituent parts.
    commit_hash, date_str, message = commit_info.split('|', 2)
    pr_string = pr_pattern.search(message)
    date = datetime.strptime(date_str.strip(), "%Y-%m-%d %H:%M:%S %z").isoformat()
    try:
      # Get the files modified by the current commit.
      changes = subprocess.check_output(['git', 'diff-tree', '--no-commit-id', '--name-status', '-r', commit_hash], cwd=args.repo_path).decode('utf-8').splitlines()

      added_tests = []
      
      for line in changes:
        status, filename = line.split()
        
        # If a test is added to args.test_dir, store it in a folder named after the commit hash
        # and add info about it to a JSON.
        if status == 'A' and filename.startswith(str(args.test_dir)): # and not filename in files_seen:
          print(f"Commit {commit_hash} adds testcase {filename}.")
          print(pr_string)
          added_tests.append(filename)
          
          file_contents = subprocess.check_output(['git', 'show', f'{commit_hash}:{filename}'], cwd=args.repo_path)

          if not filename in files_seen:
            output_dir = args.output_dir / commit_hash
          else:
            output_dir = args.output_dir / "check" / commit_hash

          files_seen.add(filename)
          output_dir.mkdir(parents=True, exist_ok=True)
          with open(os.path.join(output_dir, os.path.basename(filename)), 'wb') as f:
            f.write(file_contents)
    
    except subprocess.CalledProcessError:
      pass

    if not len(added_tests) == 0:
      commit_entry = {
        "commit": commit_hash,
        "date": date,
        "message": message.strip(),
        "added_tests": added_tests 
      }
      commit_data.append(commit_entry)


  with open(os.path.join(args.output_dir, "commit_info.json"), 'w') as f:
    json.dump(commit_data, f, indent=4)
      


if __name__ == '__main__':
  main()

