SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"

$COMPILER_DIR/clang++ -mssse3 -c small.cpp -fPIE -o small.o || exit 0
g++ small.o -o a.out || exit 0
./a.out

if [ "$?" != 0 ]; then
  exit 1
fi

