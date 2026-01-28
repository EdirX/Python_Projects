import runpy

# Run the script and extract the find_position function from its globals
script_path = r"c:\Users\franc_nyilsnf\Desktop\Corso\Python\#il 5 si trova nella posizione 3.py"
ns = runpy.run_path(script_path)
find_position = ns.get('find_position')
if find_position is None:
    raise RuntimeError('find_position not found in script')

# Test case: expected position 3 for '5' in sample string
nums = "12-1-5-2-4"
print('numbers:', nums)
print("search for '5' -> position:", find_position(nums, '5'))
