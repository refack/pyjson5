import pyjson5
import sys

def run_test():
    test_input = {"key": "line1\nline2"}
    expected_output = '{"key":"line1\\\\n\\u000Aline2"}'

    try:
        output = pyjson5.encode(test_input, multiline_strings=True)
        if output == expected_output:
            print("Custom test passed!")
            sys.exit(0)
        else:
            print(f"Custom test failed!")
            print(f"Input: {test_input}")
            print(f"Output: {output}")
            print(f"Expected: {expected_output}")
            sys.exit(1)
    except Exception as e:
        print(f"An exception occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_test()
