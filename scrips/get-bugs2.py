import os
import subprocess
import argparse
import json
import re
from datetime import datetime
from pathlib import Path

pr_re = r"PR\s?[^/]*/?[0-9]+"

def flatten_folders(folder_string):
  folder_string = folder_string.replace("/", "_")
  result, _ = os.path.splitext(folder_string)
  return result


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("repo_path", type=Path)
  parser.add_argument("test_dir", type=Path)
  parser.add_argument("output_dir", type=Path)
  args = parser.parse_args()
  
  
  # Get a list of commits in args.test_dir that contain "PR <id>" or "PR <component>/<id>
  commits = subprocess.check_output(['git', 'log', '-E', 
                                     '--grep', pr_re, 
                                     "--pretty=format:%H|%ad|%B<END>", 
                                     "--date=iso", 
                                     f"{args.test_dir}"], 
                                    cwd=args.repo_path).decode('utf-8').split("<END>\n")
  commit_data = {} 

  # If not matching commits are found, abort.
  if len(commits) <= 1:
    print ("No matching commits found.")
    return


  files_seen = set()
  pr_pattern = re.compile(pr_re)
  
  for commit_info in commits:
    # Split the formatted message into it's consituent parts.
    commit_hash, date_str, commit_message = commit_info.split('|', 2)
    pr_string = pr_pattern.search(commit_message).group(0)
    date = datetime.strptime(date_str.strip(), "%Y-%m-%d %H:%M:%S %z").isoformat()
    try:
      # Get the files modified by the current commit.
      changes = subprocess.check_output(['git', 'diff-tree', '--no-commit-id', '--name-status', '-r', commit_hash], cwd=args.repo_path).decode('utf-8').splitlines()

      for line in changes:
        status, filename = line.split()
        
        # If a test is added to args.test_dir, store it in a folder named after the commit hash
        # and add info about it to a JSON.
        if filename.startswith(str(args.test_dir)): # and not filename in files_seen:
          message = f"Commit {commit_hash} "
          if status == 'A':
            message += "adds"
          elif status == 'M':
            message += "modifies"
          elif status == 'D':
            message += "deletes"
          
          message += f" testcase {filename}."
  
          print(message)
          
          file_contents = subprocess.check_output(['git', 'show', f'{commit_hash}:{filename}'], cwd=args.repo_path)

          output_dir = args.output_dir / flatten_folders(filename) / commit_hash

          files_seen.add(filename)
          output_dir.mkdir(parents=True, exist_ok=True)
          with open(os.path.join(output_dir, os.path.basename(filename)), 'wb') as f:
            f.write(file_contents)

          if filename in commit_data:
            commit_data[filename].append({f"{commit_hash}": {"date": date, "message": commit_message, "status": status, "PR": pr_string}})
          else:
            commit_data[filename] = [{f"{commit_hash}": {"date": date, "message": commit_message, "status": status, "PR": pr_string}}]


          
    
    except subprocess.CalledProcessError:
      pass


  with open(os.path.join(args.output_dir, "commit_info.json"), 'w') as f:
    json.dump(commit_data, f, indent=4)
      


if __name__ == '__main__':
  main()

