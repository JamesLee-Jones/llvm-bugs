SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
$COMPILER_DIR/opt -instcombine small.ll -S | grep "%r = sdiv i4 %s, -8"
if [ "$?" -eq 0 ]; then
  exit 1
fi

