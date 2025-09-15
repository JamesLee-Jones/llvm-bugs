SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
OUTPUT1=$($COMPILER_DIR/clang++ -c $1 repro3.cpp -fPIE -o repro3.o; g++ repro3.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($COMPILER_DIR/clang++ -c $2 repro3.cpp -fPIE -o repro3.o; g++ repro3.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi

