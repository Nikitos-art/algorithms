import hashlib


def get_file_hash(file_path, hash_function='md5'):
    hash_obj = hashlib.new(hash_function)
    with open(file_path, 'rb') as f:
        while chunk := f.read(4096):
            hash_obj.update(chunk)
    return hash_obj.hexdigest()


def find_duplicates(list_of_files, hash_function='md5'):
    res = []
    first_file = list_of_files[0]
    rest = list_of_files[1:]
    for file in rest:
        hash1 = get_file_hash(first_file, hash_function)
        hash2 = get_file_hash(file, hash_function)
        print(f"********************* Hash 1 **********************\n {hash1} \n"
              f"********************* Hash 2 **********************\n {hash2}")
        if hash1 == hash2:
            res.append(file)
            res.insert(0, first_file)
    return set(res)


print(find_duplicates(["file1.txt", "file2.txt", "file1.txt"]))