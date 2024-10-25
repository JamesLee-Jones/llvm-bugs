import os
import requests
import subprocess
from pathlib import Path

def svn_revision_to_commit_hash(svn_revision):
  response = requests.get(f"https://reviews.llvm.org/rL{svn_revision}", allow_redirects=False)
  return response.headers['location'].split('/')[-1]
    

def download_sources(location: Path, svn_revision):
  commit_hash = svn_revision_to_commit_hash(svn_revision)

  llvm_dir = location.absolute() / 'llvm'
  llvm_build_dir = location.absolute() / 'llvm-build'
  llvm_install_dir = location.absolute() / 'llvm-install'
  
  if not llvm_dir.exists(): 
    print("DOESN'T EXIST")
    subprocess.run(["git", "clone", "https://github.com/llvm/llvm-project.git", "llvm"], cwd=location) 
    
  subprocess.run(["git", "checkout", f"{commit_hash}~1"], cwd=llvm_dir) 

  llvm_build_dir.mkdir(parents=True, exist_ok=True)
  llvm_install_dir.mkdir(parents=True, exist_ok=True)
  #if # check if version is less than 3.1
  subprocess.run([llvm_dir / 'llvm' / 'configure', f"--prefix={llvm_install_dir}", "--enable-optimized", "--disable-compiler-version-checks"], shell=True, cwd=llvm_build_dir)
  subprocess.run(["make", "-j$(nproc)"], shell=True, cwd=llvm_build_dir)
  subprocess.run(["make", "install"], shell=True, cwd=llvm_build_dir)
  #else:
  #subprocess.run(["cmake", '-DCMAKE_BUILD_TYPE="Release"', llvm_dir / 'llvm'], shell=True, cwd=llvm_build_dir)
  #subprocess.run(["make", "-j$(nproc)"], shell=True, cwd=llvm_build_dir)
  #subprocess.run(["cmake", f"-DCMAKE_INSTALL_PREFIX={llvm_install_dir}", "-P", "cmake_install.cmake"], shell=True, cwd=llvm_build_dir)
    
