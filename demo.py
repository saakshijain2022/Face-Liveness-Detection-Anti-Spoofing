from graphviz import Digraph

def blockchain_farmer_loan():
    dot = Digraph("Blockchain Farmer Loan")
    dot.attr(rankdir="LR")
    
    # Nodes
    dot.node("F", "Farmer")
    dot.node("B", "Blockchain Ledger")
    dot.node("L", "Lender (Bank)")
    dot.node("G", "Government")
    dot.node("SC", "Smart Contract")
    dot.node("DID", "Digital Identity Verification")
    
    # Edges
    dot.edge("F", "DID", "Provides Data")
    dot.edge("DID", "B", "Stores Immutable Data")
    dot.edge("B", "SC", "Triggers Loan Process")
    dot.edge("SC", "L", "Loan Approval")
    dot.edge("L", "F", "Disburses Funds")
    dot.edge("G", "B", "Regulatory Oversight")
    
    return dot

def blockchain_agriculture_supply_chain():
    dot = Digraph("Blockchain Agriculture Supply Chain")
    dot.attr(rankdir="LR")
    
    # Nodes
    dot.node("F", "Farmer")
    dot.node("D", "Distributor")
    dot.node("R", "Retailer")
    dot.node("C", "Consumer")
    dot.node("B", "Blockchain")
    dot.node("SC", "Smart Contract")
    dot.node("IPFS", "Decentralized Storage (IPFS)")
    
    # Edges
    dot.edge("F", "B", "Uploads Crop Data")
    dot.edge("B", "SC", "Triggers Transaction")
    dot.edge("SC", "D", "Approves & Transfers Goods")
    dot.edge("D", "R", "Sells to Retailer")
    dot.edge("R", "C", "Sells to Consumer")
    dot.edge("B", "IPFS", "Stores Reputation & Quality Data")
    
    return dot

# Generate and render diagrams
blockchain_farmer_loan().render("farmer_loan_diagram", format="png", cleanup=True)
blockchain_agriculture_supply_chain().render("agriculture_supply_chain", format="png", cleanup=True)
