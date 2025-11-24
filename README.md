-----

# Pet Name Generator 🐾

A simple project for understanding **LangChain** basics. This application uses OpenAI's GPT models to generate cute pet names based on the animal type and color provided by the user. It features a web interface built with **Streamlit**.

## 🚀 Features

  * **LangChain Integration:** Demonstrates basic usage of `PromptTemplate`, `OpenAI` LLM, and `StrOutputParser` using the modern LCEL syntax.
  * **Streamlit UI:** A clean and simple web interface for user interaction.
  * **Dynamic Inputs:** Accepts animal type and color to generate personalized results.

## 🛠️ Tech Stack

  * **Python 3.10+**
  * **LangChain** (Framework for LLM applications)
  * **Streamlit** (Frontend)
  * **OpenAI API** (LLM Provider)
  * **Python-Dotenv** (Environment variable management)

## 📦 Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/pet-name-generator.git
    cd pet-name-generator
    ```

2.  **Create a virtual environment (Optional but recommended):**

    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    You can install the libraries directly using pip:

    ```bash
    pip install langchain-openai langchain-core streamlit python-dotenv
    ```

## 🔑 Configuration

To run this project, you need an OpenAI API key.

1.  Create a file named `.env` in the root directory of the project.

2.  Add your OpenAI API key to the file:

    ```env
    OPENAI_API_KEY=sk-your_openai_api_key_here
    ```

## ▶️ Usage

Run the Streamlit application with the following command:

```bash
streamlit run main.py
```

The app will open in your default web browser (usually at `http://localhost:8501`).

## 📂 Project Structure

  * `main.py`: Contains the Streamlit frontend code. It handles user input and displays the results.
  * `langchain_helper.py`: Contains the logic for interacting with the OpenAI API using LangChain components.

-----
