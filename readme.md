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

The project includes a graphical user interface (GUI) built using Python Tkinter, making the application simple and easy to use. Users can browse folders, create baseline hashes, and verify file integrity through interactive buttons and a live output panel.

---

## Demo

![Demo Screenshot](demo.png)

---

# Features

- SHA-256 Hash Generation
- File Integrity Monitoring
- Modified File Detection
- Deleted File Detection
- GUI-Based Application
- Folder Selection Support
- Real-Time Integrity Checking
- JSON-Based Hash Storage
- User-Friendly Interface

---

# Technologies Used

- Python
- Tkinter
- Hashlib
- JSON
- OS Module

---

# Project Workflow

1. Select a folder using the GUI.
2. Generate SHA-256 hashes for all files.
3. Save hashes as a baseline reference.
4. Recalculate hashes during verification.
5. Compare current hashes with stored hashes.
6. Display file status results.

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

## Step 3: Run the Program

```bash
python file_integrity_checker.py
```

## Step 4: Use the GUI

- Browse and select a folder
- Click **Create Baseline**
- Click **Check Integrity**
- View results in the output panel

---

# Libraries Used

```python
import hashlib
import json
import os
import tkinter as tk
```

---

# Conclusion

The File Integrity Checker is a practical cybersecurity project that demonstrates how cryptographic hashing can be used to monitor and verify file integrity. This project improves understanding of cybersecurity concepts, hashing algorithms, and secure application development using Python.

