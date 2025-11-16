To run the BankApp, please follow these steps:

1.  **Start the FastAPI Backend:**
    Open a terminal in the project directory and run:
    ```bash
    uvicorn main:app --reload
    ```
    This will start the FastAPI server, typically on `http://127.0.0.1:8000`.

2.  **Start the Streamlit Frontend:**
    Open a **separate** terminal in the project directory (while the FastAPI server is still running) and run:
    ```bash
    streamlit run streamlit_app.py
    ```
    This will open the Streamlit application in your web browser.

You can then interact with the application through the Streamlit UI.

**Pre-configured Accounts:**
*   **Alice:** PIN `1234`, Balance `1000.0`
*   **Bob:** PIN `5678`, Balance `500.0`
*   **Charlie:** PIN `9999`, Balance `2000.0`
