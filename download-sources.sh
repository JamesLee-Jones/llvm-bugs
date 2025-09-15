#!/bin/bash

if [ $# -ne 2]
  then
    echo "No arguments supplied."
    exit 1
fi

working_folder=/home/dev/llvm-bugs/third-party
revision=$2

sudo rm -rf $working_folder
sudo mkdir $working_folder

cd $working_folder
git clone --depth 1 $revision~1 llvm

