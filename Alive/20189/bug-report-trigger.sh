SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
$COMPILER_DIR/opt -instcombine small.ll -S | grep "%C = add nsw i32 %x, %A"
if [ "$?" -eq 0 ]; then
  exit 1
fi

