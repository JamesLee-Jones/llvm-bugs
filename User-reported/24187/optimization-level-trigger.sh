SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"
$COMPILER_DIR/clang++ -c -mssse3 small.cpp -fPIE -o small.o
if [ "$?" != 0 ]; then
  exit 0
fi
g++ small.o -o a.out
if [ "$?" != 0 ]; then
  exit 0
fi
./a.out
if [ "$?" != 0 ]; then
  exit 1
fi

