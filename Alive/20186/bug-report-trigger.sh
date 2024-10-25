SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
$COMPILER_DIR/opt -instcombine small.ll -S | grep "%sub = sdiv i32 %x, -2147483648"
if [ "$?" -eq 0 ]; then
  exit 1
fi

