SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
$COMPILER_DIR/opt -instcombine small.ll -S | grep "%c1 = shl nsw i2 %x, 1"
if [ "$?" -eq 0 ]; then
  exit 1
fi

