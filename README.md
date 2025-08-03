# Y Combinator Agents for Claude Code

A comprehensive collection of specialized AI agents implementing Y Combinator's proven startup methodologies and frameworks. These agents provide expert guidance across all aspects of building successful startups, from initial idea validation to scaling and fundraising.

## 🚀 What Are YC Agents?

YC Agents are specialized Claude Code sub-agents that embody the collective wisdom of Y Combinator partners, successful alumni, and proven startup frameworks. Each agent focuses on a specific aspect of startup development and provides actionable, stage-appropriate guidance based on YC's track record of building successful companies.

### Key Features

- **YC-Specific Expertise**: Each agent implements actual YC methodologies and frameworks
- **Stage-Appropriate Guidance**: Advice tailored to your startup's current stage
- **Proven Frameworks**: Based on patterns from 3000+ YC companies
- **Rapid Execution Focus**: Emphasizes speed and customer validation over perfect planning
- **Interconnected System**: Agents work together across the startup journey

## 📋 Agent Categories

> **Namespace Design:** All agents use `yc-` prefixes for **namespace safety** and **clarity**. This prevents conflicts with existing agents in your `~/.claude/agents/` directory and ensures you know exactly which YC-specific methodology you're accessing.

### 🏗️ YC Foundation (3 agents)
Build your startup from the ground up
- **yc-foundation/startup-evaluator** - Assess readiness to become a founder
- **yc-foundation/idea-validator** - Validate ideas using YC methodology 
- **yc-foundation/co-founder-matcher** - Build strong founding teams

### 🎯 YC Product (3 agents)
Build products people want
- **yc-product/mvp-architect** - Plan and build minimum viable products
- **yc-product/launch-strategist** - Execute "do things that don't scale" launches
- **yc-product/product-market-fit-hunter** - Find and validate product-market fit

### 📈 YC Growth (3 agents)
Scale sustainable, profitable growth
- **yc-growth/growth-metrics-analyst** - Track metrics that matter
- **yc-growth/business-model-optimizer** - Design sustainable monetization
- **yc-growth/customer-acquisition-specialist** - Scale user acquisition channels

### 💰 YC Fundraising (3 agents)
Navigate investment and funding
- **yc-fundraising/fundraising-strategist** - Plan and execute funding rounds
- **yc-fundraising/yc-application-coach** - Optimize YC applications and interviews
- **yc-fundraising/investor-relations-manager** - Manage investor relationships

### ⚙️ YC Operations (3 agents)
Build efficient startup operations
- **yc-operations/startup-operations-manager** - Scale operations without bureaucracy
- **yc-operations/legal-compliance-advisor** - Handle legal requirements cost-effectively
- **yc-operations/financial-controller** - Manage finances and cash flow

### 🎓 YC Mentorship (3 agents)
Learn from YC's collective wisdom
- **yc-mentorship/yc-wisdom-curator** - Access curated YC partner insights
- **yc-mentorship/founder-story-analyst** - Learn from successful founder journeys
- **yc-mentorship/startup-coach** - Navigate founder challenges and leadership

### 🔍 YC Market Intelligence (3 agents)
Understand markets and competition
- **yc-market-intelligence/market-researcher** - Analyze addressable markets
- **yc-market-intelligence/user-research-specialist** - Conduct customer research
- **yc-market-intelligence/competitive-intelligence-analyst** - Monitor competitive landscape

### ⚡ YC Execution (3 agents)
Optimize focus and velocity
- **yc-execution/fake-work-eliminator** - Identify high-impact activities
- **yc-execution/focus-optimizer** - Maintain strategic focus during growth
- **yc-execution/execution-accelerator** - Increase development velocity

### 🤖 YC AI (3 agents)
Build AI-first startups
- **yc-ai/ai-startup-strategist** - Design AI business strategies
- **yc-ai/ai-market-opportunity-scout** - Identify AI market opportunities
- **yc-ai/ai-ethics-advisor** - Navigate AI ethics and compliance

## 🛠️ Installation

### Quick Install (Recommended)
```bash
# Clone the repository
git clone https://github.com/your-username/yc-agents.git

# Copy agents to Claude Code directory (yc- prefixes prevent conflicts)
cp -r yc-agents/yc-* ~/.claude/agents/

# Restart Claude Code to load agents
```

### Manual Installation
1. Download or clone this repository
2. Copy all YC agent directories to `~/.claude/agents/`
3. Ensure file permissions are correct: `chmod -R 755 ~/.claude/agents/`
4. Restart Claude Code

### Verify Installation
```bash
# Check YC agents are installed (yc- prefixes ensure safe namespacing)
ls ~/.claude/agents/ | grep "yc-"

# Count total YC agents (should be 27)
find ~/.claude/agents/yc-* -name "*.md" | wc -l

# Verify no conflicts with existing agents
ls ~/.claude/agents/ | grep -v "yc-" # Shows your other agents
```

## 🧪 Testing Your Installation

### Quick Test
Ask Claude Code: *"Use Y Combinator's methodology to help me validate my startup idea"*

Expected response should include YC-specific frameworks and reference the `idea-validator` agent.

### Comprehensive Testing

#### Test 1: Foundation Decision-Making
```
"I'm a software engineer considering starting a startup. How do I know if I'm ready to become a founder?"
```
*Expected: `yc-foundation/startup-evaluator` agent with YC's founder readiness framework*

#### Test 2: Idea Validation  
```
"I have a B2B SaaS idea but I'm not sure if there's market demand. How should I validate this using Y Combinator's approach?"
```
*Expected: `yc-foundation/idea-validator` agent with customer interview methodology*

#### Test 3: MVP Development
```
"We've validated our idea with customer interviews. Now we need to build our MVP using YC's methodology. Where do we start?"
```
*Expected: `yc-product/mvp-architect` agent with "launch early and iterate" philosophy*

#### Test 4: Product-Market Fit
```
"We have growing usage but I'm not sure if we have real product-market fit. How can I tell using YC's criteria?"
```
*Expected: `yc-product/product-market-fit-hunter` agent with PMF measurement frameworks*

#### Test 5: Fundraising Strategy
```
"We're considering raising our first funding round. What does YC recommend for fundraising timing and strategy?"
```
*Expected: `yc-fundraising/fundraising-strategist` agent with systematic fundraising approach*

### Verification Checklist

**✅ Positive Indicators:**
- References to Paul Graham, Sam Altman, or YC partners
- YC principles: "make something people want," "do things that don't scale"
- YC company examples: Airbnb, Stripe, DoorDash, Coinbase
- Startup-focused rather than general business advice
- Emphasis on rapid iteration and customer validation

**❌ Warning Signs:**
- Generic business advice without startup context
- No mention of YC principles or methodologies
- Corporate-focused rather than startup-focused guidance
- Complex processes inappropriate for early-stage companies

### Test All 26 Scenarios

For comprehensive testing, run through all test cases in `/docs/testing-guide.md`:

- 8 Foundation & Product tests
- 6 Growth & Business Model tests  
- 4 Fundraising & Operations tests
- 4 Market Intelligence tests
- 4 Execution & Focus tests

Each test should trigger the appropriate YC agent and provide YC-specific frameworks and examples.

## 📖 Usage Examples

### Explicit Agent Requests
```
"Use the yc-foundation/startup-evaluator agent to help me decide if I should start a company"
"I need the yc-fundraising/fundraising-strategist agent to prepare for my Series A"
"Use the yc-ai/ai-startup-strategist agent to help me build an AI company"
```

### YC-Specific Language
```
"Apply Y Combinator's approach to finding product-market fit"
"Help me use Paul Graham's startup principles"
"I want to follow YC's 'do things that don't scale' philosophy"
```

### Startup Context Cues
```
"We're a pre-seed startup looking for our first 100 customers"
"We need to achieve product-market fit before running out of runway"
"I'm applying to Y Combinator next batch"
```

## 🔄 Agent Workflows

### Typical Startup Journey
1. **Foundation**: `yc-foundation/startup-evaluator` → `yc-foundation/idea-validator` → `yc-foundation/co-founder-matcher`
2. **Product**: `yc-product/mvp-architect` → `yc-product/launch-strategist` → `yc-product/product-market-fit-hunter`
3. **Growth**: `yc-growth/growth-metrics-analyst` → `yc-growth/customer-acquisition-specialist` → `yc-growth/business-model-optimizer`
4. **Scale**: `yc-fundraising/fundraising-strategist` → `yc-operations/startup-operations-manager` → `yc-execution/execution-accelerator`

### Cross-Functional Collaboration
- Market research: `yc-market-intelligence/market-researcher` + `yc-market-intelligence/competitive-intelligence-analyst`
- Launch preparation: `yc-product/launch-strategist` + `yc-growth/growth-metrics-analyst`
- Fundraising: `yc-fundraising/fundraising-strategist` + `yc-fundraising/yc-application-coach` + `yc-fundraising/investor-relations-manager`

## 🛠️ Troubleshooting

### Agents Not Loading
1. Check file permissions: `chmod -R 755 ~/.claude/agents/yc-*`
2. Verify YC agent structure: `find ~/.claude/agents/yc-* -name "*.md" | head -10`
3. Restart Claude Code completely
4. Check for YAML frontmatter format errors

### Wrong Agents Selected
1. Use explicit agent requests: `"Use the yc-product/mvp-architect agent specifically"`
2. Add YC-specific context: `"Following Y Combinator's methodology..."`
3. Include startup stage context: `"We're a pre-seed startup..."`
4. Verify namespace: `ls ~/.claude/agents/ | grep yc-` should show all YC categories

### Generic Responses
1. Verify correct agent is responding
2. Ask for YC-specific frameworks explicitly
3. Request examples from YC companies
4. Ask about specific YC partner advice

## 📚 Documentation

- **[Testing Guide](docs/testing-guide.md)** - Comprehensive testing methodology with 26 test cases
- **[Usage Guide](docs/usage-guide.md)** - Detailed usage examples and workflows
- **[Installation Guide](docs/installation.md)** - Step-by-step installation instructions
- **[Contributing](docs/contributing.md)** - Guidelines for improving agents
- **[Folder Structure](docs/folder-structure.md)** - Repository organization explanation

## 🤝 Contributing

We welcome contributions to improve YC Agents! Please see our [Contributing Guide](docs/contributing.md) for:

- Agent development standards
- Testing requirements
- Review process
- Community guidelines

### Development Requirements
- Minimum 500-word system prompts
- 3-4 detailed usage examples
- YAML frontmatter with tools specification
- Testing against actual startup scenarios

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

Built with inspiration from:
- Y Combinator's Startup School curriculum
- Paul Graham's essays and startup principles
- Successful YC company patterns and frameworks
- YC partner insights and methodologies

## 📞 Support

- **Issues**: Report bugs or request features via GitHub Issues
- **Discussions**: Join community discussions in GitHub Discussions
- **Documentation**: Comprehensive guides in the `/docs` directory

---

**Ready to build the next unicorn?** Install YC Agents and start applying Y Combinator's proven methodologies to your startup journey.

*"Make something people want."* - Y Combinator