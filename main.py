
import json
import os
import glob
from typing import List, Dict, Any
from agents import DocumentIntelligenceAgent, MatchingAgent, DiscrepancyDetectionAgent, ResolutionAgent

# Load Configuration
INPUT_DIR = "."
OUTPUT_DIR = "output"
PO_DB_FILE = "purchase_orders.json"

def load_po_database(path: str) -> List[Dict[str, Any]]:
    try:
        with open(path, 'r') as f:
            data = json.load(f)
            return data.get("purchase_orders", [])
    except Exception as e:
        print(f"Error loading PO database: {e}")
        return []

def save_output(data: Dict[str, Any], filename: str):
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Saved output to {path}")

def main():
    print("--- Starting Agentic Invoice Reconciliation System ---")
    
    # Initialize Agents
    doc_agent = DocumentIntelligenceAgent()
    match_agent = MatchingAgent()
    discrepancy_agent = DiscrepancyDetectionAgent()
    resolution_agent = ResolutionAgent()
    
    # Load Database
    po_db = load_po_database(PO_DB_FILE)
    print(f"Loaded {len(po_db)} Purchase Orders.")
    
    # Find Invoices
    pdf_files = glob.glob("*.pdf")
    pdf_files.sort()
    
    for pdf_path in pdf_files:
        print(f"\nProcessing: {pdf_path}")
        
        # Initial Context
        context = {
            "invoice_path": pdf_path,
            "po_database": po_db,
            "extracted_data": {},
            "matched_po": None,
            "discrepancies": [],
            "recommendation": {}
        }
        
        # Pipeline Execution
        try:
            # Step 1: Extract
            context = doc_agent.process(context)
            
            # Step 2: Match
            context = match_agent.process(context)
            
            # Step 3: Check Discrepancies
            context = discrepancy_agent.process(context)
            
            # Step 4: Resolve
            context = resolution_agent.process(context)
            
            # Format Output for "API" response
            final_output = {
                "invoice_file": pdf_path,
                "extracted_invoice_number": context["extracted_data"].get("invoice_number"),
                "matched_po": context["matched_po"]["po_number"] if context.get("matched_po") else None,
                "recommendation": context["recommendation"]["action"],
                "reasoning": context["recommendation"]["reasoning"],
                "discrepancies": context["discrepancies"],
                "confidence": context["match_metadata"].get("confidence", 0) if context.get("match_metadata") else 0
            }
            
            # Save detailed JSON
            out_name = f"result_{os.path.basename(pdf_path).replace('.pdf', '.json')}"
            save_output(final_output, out_name)
            
        except Exception as e:
            print(f"FAILED to process {pdf_path}: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    main()
