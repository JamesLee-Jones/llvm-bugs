SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"
OUTPUT1=$($CXX -c small.cpp -fPIE -o small.o; g++ small.o -o a.out; ./a.out)
echo $($CXX -v)
echo $CXX
RETURN1=$?
if [ "$OUTPUT1" != 0 ] || [ "$RETURN1" != 0 ]; then
  exit 1
fi

