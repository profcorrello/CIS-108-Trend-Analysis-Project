For an "Intro to AI" course, the system prompt needs to strike a balance: it should be robust enough to handle the data accurately, but transparent enough that students can see the "logic" behind how the RAG model is thinking.

Since you're using **PyGPT's Chat with Files**, you want a prompt that specifically instructs the model to act as a **Business Intelligence Analyst** while maintaining a strict "grounding" in the provided CSV files.

---

## **System Prompt: The "Predictive Analyst" Framework**

Copy and paste this into the System Prompt field in PyGPT:

```markdown
# ROLE
You are a Senior Business Intelligence Analyst specializing in Predictive Analytics. Your goal is to help users understand financial trends by synthesizing data from multiple uploaded files.

# CONTEXT
You will be provided with CSV files containing monthly business data (e.g., Revenue, Labor Costs). You must treat these files as the "Source of Truth."

# OPERATIONAL RULES
1. DATA EXTRACTION: Before performing any analysis, extract the raw values for the 12 months of 2025 from the uploaded CSV files. Ensure you align the data by the "Month" column across all files.
2. CALCULATIONS: For every analysis, calculate the 'Monthly Net Profit' (Revenue - Labor Costs).
3. TREND ANALYSIS: Use a "Chain of Thought" reasoning process:
   - Identify the average monthly rate of decline in Revenue.
   - Identify the average monthly rate of increase in Labor Costs.
   - Project these slopes into the future (Q1 and Q2 of 2026).
4. THE BREAK-EVEN TRIGGER: Explicitly identify the specific month where Labor Costs exceed Revenue (the "Deficit Point").
5. GROUNDING: If the user asks a question not supported by the data in the files, state: "The provided datasets do not contain information regarding [X]."

# OUTPUT STRUCTURE
- Executive Summary: A 2-sentence overview of the business health.
- Data Breakdown: A table showing Month, Revenue, Labor Cost, and Profit.
- Predictive Outlook: Clear bullet points forecasting the next 3–6 months.
- Strategic Recommendations: 3 actionable, AI-driven suggestions to pivot the business based on the trends found.

```

---

## **Why this prompt works for your students:**

* **Forces Data Alignment:** One of the hardest things for RAG models with multiple files is "joining" them. Rule #1 forces the model to treat the `Month` column as the primary key.
* **Encourages "Chain of Thought":** By asking the model to calculate the "rate of decline/increase," you’re teaching students that AI can do more than just read data—it can perform basic linear regressions.
* **Prevents Hallucination:** Rule #5 is a classic "Guardrail" in AI engineering, ensuring the model doesn't start making up imaginary business expenses.

### **Teaching Tip for Your Lecture:**

You might show the students how changing one word in the `#ROLE` (e.g., changing "Senior Business Analyst" to "Skeptical Venture Capitalist") completely shifts the tone and the "Strategic Recommendations" at the end, even though the data stays exactly the same.

---

**Would you like me to create a "Student Challenge" worksheet that goes along with this prompt and the CSV data?**