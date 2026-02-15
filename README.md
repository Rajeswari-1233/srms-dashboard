
# SRMS Dashboard (DSA-Powered)

Interactive web dashboard for **Student Result Management System** that showcases **DSA**:
- Singly **Linked List** for storage
- **Merge Sort** on the linked list to generate rank list (descending by marks)
- **Binary Search** by roll number over an auxiliary array
- **Hash index** to prevent duplicate roll numbers

## Run locally
```bash
# 1) create & activate venv (optional but recommended)
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# 2) install deps
pip install -r requirements.txt

# 3) run
python app.py
# open http://127.0.0.1:5000
```

Data persists in `data.json`.
