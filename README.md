# Agentic Invoice Reconciliation System

A robust multi-agent system for automating invoice processing, matching, and reconciliation.

## Features
*   **Multi-Agent Architecture**: Decoupled agents for extracting, matching, auditing, and deciding.
*   **Fuzzy Matching**: Matches invoices to POs even without explicit references or with slight spelling variations.
*   **Discrepancy Detection**: Identifies price variances, quantity mismatches, and total calculation errors.
*   **Explainable AI**: Every decision comes with a detailed reasoning trace.

## Project Structure
*   `agents.py`: Contains the 4 core agent classes.
*   `main.py`: The orchestration pipeline.
*   `purchase_orders.json`: The "database" of valid POs.
*   `Reconciliation_Rules.md`: The logic source of truth.
*   `output/`: Generated JSON reports for each invoice.

## Setup & Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the System**:
    ```bash
    python main.py
    ```

3.  **Check Results**:
    Inspect the `output/` directory for detailed JSON results.

## Demo Walkthrough
See [DEMO_WALKTHROUGH.md](DEMO_WALKTHROUGH.md) for a step-by-step explanation of the agent decisions on the test dataset.

## Analysis & Architecture
See [ANALYSIS.md](ANALYSIS.md) for detailed discussion on OCR limitations, scaling strategies, and architectural decisions.

## 📊 Execution Results

| Invoice | Type | Match Method | Discrepancies | Final Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Invoice 1** (Baseline) | Clean PDF | Exact PO Ref | None | **✅ Auto Approve** |
| **Invoice 2** (Scanned) | Scanned | Exact PO Ref | Total Mismatch | **🚩 Flag for Review** |
| **Invoice 3** (Format) | Diff Format | Exact PO Ref | None | **✅ Auto Approve** |
| **Invoice 4** (Price Trap) | Clean PDF | Exact PO Ref | **Price Mismatch (10%)** | **🚩 Flag for Review** |
| **Invoice 5** (Missing PO) | Clean PDF | **Fuzzy Logic** | Fuzzy Match Warning | **🚩 Flag for Review** |

### Critical Test Highlights
*   **Invoice 4**: The system correctly detected a unit price of £88.00 vs £80.00 in the PO (10% variance), triggering a review.
*   **Invoice 5**: The Matching Agent successfully deduced `PO-2024-005` based on supplier and total matches, but the Resolution Agent correctly flagged it because the invoice lacked an explicit reference.
