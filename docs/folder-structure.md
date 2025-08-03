# YC Agents Folder Structure

Recommended folder organization for YC Startup School subagents under the `yc/` directory.

## Directory Structure

```
yc/
├── foundation/
│   ├── startup-evaluator.md
│   ├── idea-validator.md
│   └── co-founder-matcher.md
├── product/
│   ├── mvp-architect.md
│   ├── launch-strategist.md
│   └── product-market-fit-hunter.md
├── growth/
│   ├── growth-metrics-analyst.md
│   ├── business-model-optimizer.md
│   └── customer-acquisition-specialist.md
├── fundraising/
│   ├── fundraising-strategist.md
│   ├── yc-application-coach.md
│   └── investor-relations-manager.md
├── operations/
│   ├── startup-operations-manager.md
│   ├── legal-compliance-advisor.md
│   └── financial-controller.md
├── mentorship/
│   ├── yc-wisdom-curator.md
│   ├── founder-story-analyst.md
│   └── startup-coach.md
├── market-intelligence/
│   ├── market-researcher.md
│   ├── user-research-specialist.md
│   └── competitive-intelligence-analyst.md
├── execution/
│   ├── fake-work-eliminator.md
│   ├── focus-optimizer.md
│   └── execution-accelerator.md
├── ai/
│   ├── ai-startup-strategist.md
│   ├── ai-market-opportunity-scout.md
│   └── ai-ethics-advisor.md
└── README.md
```

## Design Principles

### Functional Grouping
- **foundation/**: Core startup decision-making and team building
- **product/**: MVP development and product-market fit
- **growth/**: Scaling and monetization strategies
- **fundraising/**: Investment and funding guidance
- **operations/**: Company infrastructure and compliance
- **mentorship/**: Learning and ongoing guidance
- **market-intelligence/**: Research and competitive analysis
- **execution/**: Focus and productivity optimization
- **ai/**: Modern AI-first startup approaches

### Naming Conventions
- Folder names use lowercase with hyphens for multi-word names
- Agent files use kebab-case matching existing conventions
- Clear, descriptive names that reflect YC curriculum areas

### Organization Logic
- Logical progression from startup formation through scaling
- Groups related expertise areas together
- Separates AI-specific agents reflecting YC's current focus
- Maintains consistency with YC Startup School curriculum structure

### Documentation
- Root-level README.md for overall YC agent documentation
- Each folder could contain its own README.md if needed
- Consistent with existing agent repository structure

## Usage Benefits

1. **Easy Navigation**: Clear functional grouping makes finding relevant agents intuitive
2. **Scalability**: Structure supports adding new agents to existing categories
3. **Workflow Support**: Folder organization matches common startup development workflows
4. **YC Alignment**: Structure directly reflects YC Startup School curriculum organization
5. **Maintenance**: Grouped agents make updates and management more efficient

## Implementation Notes

- Structure supports both sequential and collaborative agent workflows
- Allows for easy integration with existing Claude Code agent system
- Maintains compatibility with current agent deployment processes
- Supports future expansion of YC-specific agent capabilities