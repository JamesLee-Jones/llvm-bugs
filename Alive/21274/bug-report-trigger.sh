SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
$COMPILER_DIR/opt -instcombine small.ll -S | grep "%r = srem i4 %X, %Y"
if [ "$?" -eq 0 ]; then
  exit 1
fi

