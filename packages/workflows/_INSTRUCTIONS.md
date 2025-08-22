# Workflows Package - LangGraph AI Workflows

This package contains LangGraph workflow definitions for deterministic real estate analysis pipelines.

## Purpose
- AI workflow orchestration for property analysis
- Deterministic pipelines with retry logic
- Real estate domain-specific AI processes

## Structure
```
packages/workflows/
├── src/
│   ├── workflows/      # LangGraph workflow definitions
│   ├── nodes/         # Individual workflow nodes
│   ├── schemas/       # Workflow state schemas
│   └── utils/         # Workflow utilities
├── dist/              # Built workflows
└── package.json       # Package configuration
```

## Workflows to Implement
- Property Analysis Workflow (ingest → comp → underwrite → memo)
- Document Processing Workflow (parse → extract → analyze)
- Comparable Analysis Workflow (search → filter → adjust)
- Underwriting Workflow (calculate → scenario → sensitivity)
- IC Memo Generation Workflow (compile → format → export)
- LOI Generation Workflow (draft → review → finalize)

## Guidelines
- Use LangGraph for deterministic state machines
- Implement proper error handling and retry logic
- Include human-in-the-loop review gates
- Ensure all outputs have citations and confidence scores
- Follow real estate domain best practices
