# ISM2411 Lab 02 — Python Setup & Terminal Debugging

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 hello_ex3.py
python3 hello.py
```

[hello_ex3.py](hello_ex3.py) · [hello.py](hello.py)

## Overview

I used `pwd` to check my working directory, `ls` to list files and `cd` to switch folders. Running the same command from two different folders produced two different greetings because each folder had its own copy of `hello.py`.

The two scripts now have distinct filenames.

## hello_ex3.py



Run `python3 hello_ex3.py`

```text
Hello, ISM2411!
```

## hello.py



Run `python3 hello.py`

```text
Lucas Morschel — Finance major
```

## Debugging notes

**Exercise 6 · NameError**

I got a NameError on line 1. The error told me that "primt" was not
defined and suggested that I probably meant "print." This showed me that I
misspelled the print command.


**Exercise 7 · Relative paths**

The first attempt failed because I was in the ism2411 folder and there was
no hello.py file there. The second attempt worked because I used the
correct relative path, module02/hello.py, which told Python where the file
was located.
