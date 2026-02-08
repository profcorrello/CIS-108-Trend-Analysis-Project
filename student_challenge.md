This worksheet is designed to guide your **Intro to AI** students through the RAG process, moving from raw data to AI-generated insights. It’s structured to test their ability to validate the AI's math while exploring how RAG handles multi-file synthesis.

---

## **Student Challenge: The 2025 "Break-Even" Analysis**

### **Objective**

To use an AI model with **RAG (Retrieval-Augmented Generation)** to analyze the financial health of a small business and predict its future viability.

---

### **Part 1: The Setup**

1. **Prepare the Data:** Save the two CSV files (`monthly_revenue_2025.csv` and `monthly_labor_costs_2025.csv`) to your local machine.
2. **Configure PyGPT:** * Set the **System Prompt** to the "Predictive Analyst" framework provided in class.
* Enable **Chat with Files**.
* Upload both CSV files.



---

### **Part 2: The Inquiry**

Enter the following prompt into PyGPT:

> *"Analyze the attached 2025 revenue and labor cost data. Provide a month-by-month profit breakdown, identify the exact month when the business becomes unprofitable, and project the total net loss for Q1 2026 if these trends continue."*

---

### **Part 3: Verification & Analysis**

*Compare the AI’s response against your own calculations.*

1. **The "Grounding" Check:** Did the AI correctly identify the Revenue for August 2025?
* *CSV Value:* ___________
* *AI Value:* ___________


2. **The Math Check:** Calculate the profit for **October 2025** manually ().
* *Manual Calculation:* ___________
* *AI Calculation:* ___________


3. **The Inflection Point:** According to the AI, what is the "Break-Even" month? Look closely at the data—does the AI realize that December’s costs ($28,500) have surpassed December’s revenue ($26,500)?
4. **The Hallucination Test:** Ask the AI: *"What was the business's spending on marketing in 2025?"* * *Observation:* Does the AI correctly state the data is missing, or does it try to "guess"?

---

### **Part 4: Critical Thinking**

*Reflect on the RAG process and answer the following:*

* **Data Synthesis:** How did the AI handle having the data split into two separate files? Did it successfully "align" the months?
* **Predictive Value:** The AI projected a Q1 2026 outlook. Based on the **slope** of the lines, do you think its prediction is a simple linear projection, or did it offer more nuanced reasoning?
* **The "Human in the Loop":** If you were the business owner, would you trust the AI’s "Strategic Recommendations" without seeing the underlying math? Why or why not?

---

> **Instructor's Note:** Since you’ve been working with **n8n** and **Docker**, a great "extra credit" or follow-up for your students would be to ask them how they might automate this. Could an n8n workflow watch a folder for new CSVs and automatically send this "Break-Even" alert to a manager?

**Would you like me to provide the "Answer Key" for the manual calculation portions of this worksheet?**