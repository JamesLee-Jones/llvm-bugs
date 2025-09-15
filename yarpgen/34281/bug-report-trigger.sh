SCRIPT_DIR=$(dirname "$0")
cd $SCRIPT_DIR
OUTPUT1=$($COMPILER_DIR/clang++ -c -O0 driver.cpp func.cpp -fPIE; gcc driver.o func.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($COMPILER_DIR/clang++ -c -O1 driver.cpp func.cpp -fPIE; gcc driver.o func.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi

