# FILE-INTEGRITY-CHECKER

## COMPANY: CODTECH IT SOLUTIONS

## NAME: GOURAHARI SAHOO

## INTERN ID: CTIS9570

## DOMAIN: CYBER SECURITY & ETHICAL HACKING

## DURATION: 6 WEEKS

## MENTOR: NEELA SANTOSH KUMAR

---
 
# File Integrity Checker

## Description

The File Integrity Checker is a cybersecurity project developed to monitor file security and detect unauthorized modifications in files and folders. The main purpose of this project is to ensure file integrity by generating and comparing cryptographic hash values.

This application calculates SHA-256 hash values for files and stores them as baseline references. During integrity verification, the program recalculates current hash values and compares them with the stored hashes. If any file is modified, removed, or tampered with, the system identifies the change immediately.

The project  uses a command-line interface (CLI) in Python, making it suitable for automation and terminal-based use. Users can create baseline hashes for a folder and verify file integrity with simple commands.

---

## Demo

![Demo Screenshot](demo2.png)

---

# Features

- SHA-256 Hash Generation
- File Integrity Monitoring
- Modified File Detection
- Deleted File Detection
- Command-Line Interface
- Folder Hash Baseline Creation
- JSON-Based Hash Storage
- Easy Terminal Usage

---

# Technologies Used

- Python
- Tkinter
- Hashlib
- JSON
- OS Module

---

# Project Workflow

1. Create a baseline hash file for a specified folder.
2. Save hashes to `file_hashes.json`.
3. Recalculate hashes during verification.
4. Compare current hashes with stored hashes.
5. Display file status results.

---

# Output Status

- `[OK]` → File is unchanged
- `[MODIFIED]` → File has been changed
- `[REMOVED]` → File has been deleted

---

# How to Run

## Step 1: Install Python

Download and install Python from the official website.

## Step 2: Save the Script

Save the project file as:

```bash
file_integrity_checker.py
```

## Step 3: Create a Baseline

```bash
python file_integrity_checker.py create "C:\path\to\folder"
```

## Step 4: Check Integrity

```bash
python file_integrity_checker.py check
```

---

# Libraries Used

```python
import argparse
import hashlib
import json
import os
import sys
```

---

# Conclusion

The File Integrity Checker is a practical cybersecurity project that demonstrates how cryptographic hashing can be used to monitor and verify file integrity.

