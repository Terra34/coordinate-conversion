# coordinate-conversion

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

---

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

---

### 3. Activate the environment

```bash
source .venv/bin/activate
```

---

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Run

```bash
python converter.py \
    --ply image1.ply image2.ply image3.ply \
    --traj traj.txt \
    --out_dir output/
```
