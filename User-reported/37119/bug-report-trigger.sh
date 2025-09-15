SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR

$COMPILER_DIR/clang++ -c -O0 repro3.cpp -fPIE -o repro3.o || exit 0
g++ repro3.o -o a.out || exit 0
OUTPUT1=$(./a.out)
RETURN1=$?

$COMPILER_DIR/clang++ -c -O2 repro3.cpp -fPIE -o repro3.o || exit 0
g++ repro3.o -o a.out || exit 0
OUTPUT2=$(./a.out)
RETURN2=$?

if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi

