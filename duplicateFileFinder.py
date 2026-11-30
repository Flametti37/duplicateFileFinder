import hashlib
import os
import time

root = input("Enter directory path: ")
outputPath = input("Enter output file path: ")
outputName = input("Enter output file name: ")
fileDict = {}

def dfs(root):
   
    dirs = []

# scans the dir
    try:
        scanned = os.scandir(root)

# if dir and not appdata, add path to list
        for i in scanned:
            if i.is_dir(follow_symlinks=False) and i.name.lower() != "appdata":
                dirs.append(i.path)

# run the dfs on the list
        for d in dirs:
            dfs(d)
    except OSError:
        return

# scan the files in the selected dir
    try:
        dirScanner(root, fileDict)
    except OSError:
        pass

# scans for files in selected dir
def dirScanner(path, files):
    dirObjects = os.scandir(path)

# if file that's not 0B, grab size    
    for i in dirObjects:
        if i.is_file(follow_symlinks=False):
            try:
                size = i.stat().st_size

                if size == 0:
                    continue
            except OSError:
                continue

# add filepaths to dict using size as key and path as value
            if size not in files:
                files.update({size : [i.path] }) 
            else:
                files[size].append(i.path)
    return files

# condenses dict to only contain a size with >1 file
def condenser(files):
    print("Starting the Condensing phase!")
    dupesDict = {}    
    start = time.perf_counter()
    
    for key in files:
        if len(files[key]) > 1:
            dupesDict.update({key : files[key]})
        else:
            pass  
    print(f"\nCondensing took {time.perf_counter() - start:.4f} seconds!")

    return dupesDict

def hashFunction(dictWithDuplicates):

    print("Starting the Hashing phase!\nCurrently Hashing file:")
    start = time.perf_counter()

    d = dictWithDuplicates # size : paths
    dh = {} # dictWithHashes // hash : paths

    for size in sorted(d, reverse=True):
        
        for i in d[size]:

            if os.path.isfile(i):
                try:
                    with open(i, 'rb') as currentFile:
                        h = hashlib.blake2b(digest_size=24)

                        print(f"\r{i[-60:]:<60}", end="", flush=True)
                        
                        while chunk := currentFile.read(1024 * 1024):
                            h.update(chunk)

                        blakegest = h.hexdigest()

# saves the key as a string for easy printing later
                        key = f"{blakegest} --  {size / (1024 ** 2):,.2f} MB"

                        if key not in dh:
                            dh[key] = [i]
                        else:
                            dh[key].append(i)

                except OSError:
                    continue
            else:
                pass
    print(f"\nHashing took {time.perf_counter() - start:.4f} seconds!")
    return(dh)


def pretty(outputPath, outName, hashAndFilesDict):

    hfd = hashAndFilesDict

    with open(os.path.join(outputPath, outName), "w", encoding="utf-8") as outFile:
        for key in hfd:     
            if  len(hfd[key]) > 1:
                print(f"{key}:", file=outFile)
                for value in hfd[key]:
                    print(f"\t{value}", file=outFile)




if os.path.isdir(root):
    start = time.perf_counter()
    print("Scan has been started!")
    dfs(root)
    print(f"\nScanning took {time.perf_counter() - start:.4f} seconds!")
    pretty(outputPath, outputName, hashFunction(condenser(fileDict)))
    print(f"\nTotal time elapsed: {time.perf_counter() - start:.4f} seconds!")

else:
    print("Invalid directory")



