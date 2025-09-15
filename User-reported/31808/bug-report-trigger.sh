SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
OUTPUT1=$($COMPILER_DIR/clang++ -c -O3 small.cpp -fPIE -o small.o; gcc small.o -o a.out; ./a.out | grep "FAIL")
RETURN1=$?
OUTPUT2=$($COMPILER_DIR/clang++ -c -O1 small.cpp -fPIE -o small.o; gcc small.o -o a.out; ./a.out | grep "FAIL")
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi

