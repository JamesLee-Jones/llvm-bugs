SCRIPT_DIR=$(dirname "$0")
cd "$SCRIPT_DIR"
OUTPUT1=$($CXX -c -O0 small.cc -fPIE -o small.o; g++ small.o -o a.out; ./a.out)
RETURN1=$?
OUTPUT2=$($CXX -c -O2 small.cc -fPIE -o small.o; g++ small.o -o a.out; ./a.out)
RETURN2=$?
if [ "$OUTPUT1" != "$OUTPUT2" ] || [ "$RETURN1" != "$RETURN2" ]; then
  exit 1
fi

