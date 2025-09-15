SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"
OUTPUT1=$($COMPILER_DIR/clang++ -c small.cpp -fPIE -o small.o; g++ small.o -o a.out; ./a.out)
echo $($COMPILER_DIR/clang++ -v)
echo $COMPILER_DIR/clang++
RETURN1=$?
if [ "$OUTPUT1" != 0 ] || [ "$RETURN1" != 0 ]; then
  exit 1
fi

