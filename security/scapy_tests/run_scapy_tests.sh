#!/bin/bash
# Run Scapy Attack Vector Tests
#
# This script runs all Scapy-based security tests for gr-packet-protocols

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
OUTPUT_DIR="$SCRIPT_DIR/output"

echo "=========================================="
echo "Scapy Attack Vector Testing Suite"
echo "=========================================="
echo ""

PYTHON_BIN="${PYTHON_BIN:-/usr/bin/python3}"

# Prefer the in-tree build so parser tests use the same module as ctest.
if [ -d "$PROJECT_ROOT/build/test_modules" ]; then
    export PYTHONPATH="$PROJECT_ROOT/build/test_modules${PYTHONPATH:+:$PYTHONPATH}"
fi
if [ -d "$PROJECT_ROOT/build/lib" ]; then
    export LD_LIBRARY_PATH="$PROJECT_ROOT/build/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi

# Check for Scapy
if ! "$PYTHON_BIN" -c "import scapy" 2>/dev/null; then
    echo "ERROR: Scapy is not installed"
    echo "Install with: pip install scapy"
    exit 1
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Run attack vector tests
echo "Running attack vector tests..."
echo ""

cd "$SCRIPT_DIR"

if "$PYTHON_BIN" test_scapy_attack_vectors.py --output "$OUTPUT_DIR"; then
    echo ""
    echo "[PASS] Attack vector tests completed"
else
    echo ""
    echo "[FAIL] Attack vector tests failed"
    exit 1
fi

echo ""

# Run protocol parser tests. Import failure is a real failure, not a skip.
echo "Running protocol parser security tests..."
echo ""

if "$PYTHON_BIN" test_protocol_parsers.py --iterations 10; then
    echo ""
    echo "[PASS] Protocol parser tests completed"
else
    parser_rc=$?
    echo ""
    echo "[FAIL] Protocol parser tests failed (exit $parser_rc)"
    exit 1
fi

echo ""
echo "=========================================="
echo "All tests completed"
echo "=========================================="
echo "Test output saved to: $OUTPUT_DIR"

