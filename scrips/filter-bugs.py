import json
import argparse
from datetime import datetime
from pathlib import Path

def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("commit_info", type=Path)
  parser.add_argument("after", type=lambda s: datetime.strptime(s, '%Y-%m-%d'))
  args = parser.parse_args()

  result = []
  with open(args.commit_info) as f:
    commit_info = json.load(f)

    for commit in commit_info:
      if datetime.fromisoformat(commit['date']).replace(tzinfo=None) >= args.after:
        result.append(commit['commit'])
  
  print(*result, sep='\n')
    


if __name__ == '__main__':
  main()

