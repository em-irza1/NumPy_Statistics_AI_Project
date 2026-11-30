# 📊 NumPy Statistics Analyzer with Groq AI

A Python-based statistical analysis application that uses NumPy to calculate statistical values and Groq AI to generate simple-English explanations of the results.

## ✨ Features

- Accepts 10 numerical inputs from the user.
- Calculates Mean, Median, Maximum, Minimum and Sum.
- Sorts numbers in ascending order.
- Filters numbers greater than the mean.
- Uses Groq API to generate AI-powered explanations.
- Uses environment variables to protect API credentials.
- Organized code with reusable Python functions.

## 🛠️ Technologies Used

- Python
- NumPy
- Groq API
- python-dotenv

## 📁 Project Structure

```text
NumPy_Statistics_AI_Project/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/em-irza1/NumPy_Statistics_AI_Project.git
```

### 2. Open the Project Folder

```bash
cd NumPy_Statistics_AI_Project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project folder and add:

```env
GROQ_API_KEY=your_actual_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder with your own Groq API key.

### 5. Run the Application

```bash
python app.py
```

## 📈 Example Input

```text
5, 7, 9, 7, 8, 7, 6, 4, 9, 2
```

## 📊 Example Statistical Results

| Statistic | Result |
|---|---:|
| Mean | 6.4 |
| Median |
