import hashlib
import os
import time

root = input("Enter directory path: ")
outputPath = input("Enter output file path: ")
fileDict = {}

def dfs(root):
   
    dirs = []

    try:
        scanned = os.scandir(root)

        for i in scanned:
            if i.is_dir(follow_symlinks=False) and i.name.lower() != "appdata":
                dirs.append(i.path)

        for d in dirs:
            dfs(d)
    except OSError:
        return
    try:
        dirScanner(root, fileDict)
    except OSError:
        pass
def dirScanner(path, files):
    dirObjects = os.scandir(path)
    for i in dirObjects:
        if i.is_file(follow_symlinks=False):
            try:
                size = i.stat().st_size

                if size == 0:
                    continue
            except OSError:
                continue
            if size not in files:
                files.update({size : [i.path] }) 
            else:
                files[size].append(i.path)
    return files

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

    d = dictWithDuplicates
    dh = {} # dictWithHashes

    for key in d:

        for i in d[key]:

            if os.path.isfile(i):
                try:
                    with open(i, 'rb') as currentFile:
                        h = hashlib.blake2b(digest_size=24)

                        print(f"\r\x1B[2K{i[-60:]:<60}", end="", flush=True)
                        
                        while chunk := currentFile.read(1024 * 1024):
                            h.update(chunk)

                        blakegest = h.hexdigest()

                        if blakegest not in dh:
                            dh.update({blakegest : [i] }) 
                        else:
                            dh[blakegest].append(i)
                except OSError:
                    continue
            else:
                pass
    print(f"\nHashing took {time.perf_counter() - start:.4f} seconds!")
    return(dh)


def pretty(outputPath, hashAndFilesDict):

    hfd = hashAndFilesDict

    with open(os.path.join(outputPath, "duplicates.txt"), "w", encoding="utf-8") as outFile:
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
    pretty(outputPath, hashFunction(condenser(fileDict)))
    print(f"\nTotal time elapsed: {time.perf_counter() - start:.4f} seconds!")

else:
    print("Invalid directory")



