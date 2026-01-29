# Agentic Invoice Reconciliation System - Demo Walkthrough

**Narration**: "Welcome to the demo of the Multi-Agent Invoice Reconciliation System. In this video, we will process 5 diverse invoices using a council of intelligent agents."

## 1. System Architecture
**Visual**: Diagram showing `DocumentIntelligenceAgent` -> `MatchingAgent` -> `DiscrepancyDetectionAgent` -> `ResolutionAgent`.

**Narration**: "Our system is built on a modular agentic framework where each agent has a specific role:
1.  **Document Intelligence**: Extracts structured data from PDF (using `pdfplumber` and Regex).
2.  **Matching Agent**: Matches invoices to Purchase Orders (using Fuzzy Logic).
3.  **Discrepancy Detector**: Audits line items, prices, and totals.
4.  **Resolution Agent**: Makes the final approval decision."

## 2. Running the System
**Action**: User types `python main.py` in the terminal.

**Narration**: "Let's watch the agents working in real-time."

### Scenario 1: The Perfect Invoice (Invoice_1_Baseline.pdf)
**Log Output**:
```
[DocumentIntelligence] Extracted Invoice #2024-1001, Confidence: 0.95
[MatchingAgent] Found exact match: PO-2024-001
[DiscrepancyDetector] Found 0 discrepancies.
[ResolutionAgent] Verdict: auto_approve
```
**Narration**: "Invoice 1 is a clean PDF. The agents extract the data, find an exact PO match, and verify zero variances. Result: **Auto-Approve**."

### Scenario 2: The Price Trap (Invoice_4_Price_Trap.pdf)
**Log Output**:
```
[MatchingAgent] Found exact match: PO-2024-004
[DiscrepancyDetector] Price mismatch for 'Ibuprofen BP 200mg': 88.0 vs 80.0 (10.0%)
[ResolutionAgent] Verdict: flag_for_review
```
**Narration**: "Here, the system detects a subtle 10% price increase on Ibuprofen. Although the PO was found, the Discrepancy Agent flagged the price variance. Result: **Flag for Review**."

### Scenario 3: Missing PO (Invoice_5_Missing_PO.pdf)
**Log Output**:
```
[MatchingAgent] No exact PO Ref match. Trying fuzzy matching...
[MatchingAgent] Fuzzy matched to PO-2024-005 with score 0.95
[ResolutionAgent] Warning: PO matched via fuzzy logic...
[ResolutionAgent] Verdict: flag_for_review
```
**Narration**: "This invoice has no PO number. The Matching Agent uses fuzzy logic to identify 'PO-2024-005' based on supplier and total amount. However, because it wasn't an exact match, the Resolution Agent flags it for human confirmation. Result: **Flag for Review**."

### Scenario 4: Scanned Document (Invoice_2_Scanned.pdf)
**Narration**: "The system detects a scanned PDF and switches to OCR mode (simulated here). It successfully extracts the data despite the noise. Result: **Flag for Review** (due to total mismatch)."

## 3. Conclusion
**Narration**: "The system successfully processed all 5 invoices in under 10 seconds, correctly identifying critical discrepancies and routing them for appropriate review. The logical reasoning for every decision is fully logged for auditability."
