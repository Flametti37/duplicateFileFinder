import os
import hashlib

root = input("Enter directory path: ")
fileDict = {}


def dfs(root):
   
    dirs = []
    scanned = os.scandir(root)

    for i in scanned:
        if i.is_dir() == True:
            dirs.append(i.path)
    for d in dirs:
        dfs(d)
    dirScanner(root, fileDict)

def dirScanner(path, files):
    dirObjects = os.scandir(path)
    for i in dirObjects:
        size = os.path.getsize(i)
        if size not in files:
            files.update({size : [i.path] }) 
        else:
            files[size].append(i.path)

    return files

def condenser(files):
    print("Starting the Condensing phase!")
    dupesDict = {}    

    for key in files:
        if len(files[key]) > 1:
            dupesDict.update({key : files[key]})
        else:
            pass  

    return dupesDict

def hashFunction(dictWithDuplicates):

    print("Starting the Hashing phase!\nCurrently Hashing file:")

    d = dictWithDuplicates
    dh = dictWithHashes = {}

    for key in d:

        for i in d[key]:

            if os.path.isfile(i):
                with open(i, 'rb') as currentFile:
                    h = hashlib.blake2b(digest_size=24)

                    print(f"\r\x1B[2K{i}", end="", flush=True)
                    
                    while chunk := currentFile.read(1024 * 1024):
                        h.update(chunk)

                    blakegest = h.hexdigest()

                    if blakegest not in dh:
                        dh.update({blakegest : [i] }) 
                    else:
                        dh[blakegest].append(i)
            else:
                pass

    return(dh)


def pretty(hashAndFilesDict):

    hfd = hashAndFilesDict

    for key in hfd:     
        if  len(hfd[key]) > 1:
            print(f"{key}:")
            for value in hfd[key]:
                print(f"\t{value}")


if os.path.isdir(root):

    print("Scan has been started!")
    dfs(root)
else:
    print("Invalid directory")

condenser(fileDict)

pretty(hashFunction(condenser(fileDict)))

