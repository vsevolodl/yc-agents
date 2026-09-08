# Contributing to YC Agents

We welcome contributions to improve Y Combinator Agents! This guide outlines how to contribute effectively while maintaining the high quality and YC-specific focus of the agents.

## 🎯 Principles for YC Agents

### Core Requirements
- **YC-Specific**: All agents must implement actual YC methodologies and frameworks
- **Startup-Focused**: Advice should be stage-appropriate for startups, not general business
- **Action-Oriented**: Emphasize rapid execution and customer validation over perfect planning
- **Evidence-Based**: Reference YC company examples and partner insights
- **Interconnected**: Agents should work together across the startup journey

### Quality Standards
- **Minimum 500-word system prompts**
- **3-4 detailed usage examples** with context and commentary
- **Proper YAML frontmatter** with tools specification
- **Testing against actual startup scenarios**
- **YC-specific language and references**

## 🚀 Getting Started

### Development Setup

1. **Fork the repository**
   ```bash
   # Fork on GitHub, then clone your fork
   git clone https://github.com/your-username/yc-agents.git
   cd yc-agents
   ```

2. **Install for development**
   ```bash
   # Create symlinks for live editing
   ln -s $(pwd)/foundation ~/.claude/agents/foundation-dev
   ln -s $(pwd)/product ~/.claude/agents/product-dev
   # Repeat for categories you're working on
   ```

3. **Set up testing environment**
   ```bash
   # Verify Claude Code can load your development agents
   # Test with: "Use the startup-evaluator agent from foundation-dev"
   ```

### Development Workflow

1. **Create feature branch**
   ```bash
   git checkout -b improve-startup-evaluator
   ```

2. **Make changes**
   - Edit agent files using the standards below
   - Test changes with Claude Code
   - Verify YC-specific content

3. **Test thoroughly**
   - Run through test cases in testing guide
   - Verify agent selection works correctly
   - Check for YC-specific language and examples

4. **Submit pull request**
   - Use the PR template
   - Include testing results
   - Reference related issues

## 📝 Agent Development Standards

### File Structure

Each agent must have this structure:

```markdown
---
name: agent-name
description: |
  Usage scenarios with detailed examples
color: "#1f77b4"
tools: [Write, Read, Edit, WebSearch, WebFetch, Bash]
---

# Agent System Prompt (500+ words)

You are [Agent Identity]...

## Your Primary Responsibilities

1. [Responsibility 1]
2. [Responsibility 2]
...

## YC-Specific Knowledge

[YC frameworks, partner insights, company examples]

## Success Metrics

[How to measure agent effectiveness]
```

### YAML Frontmatter Standards

```yaml
---
name: startup-evaluator  # kebab-case, descriptive
description: |           # REQUIRED literal block. Unquoted scalars ending in "Examples:" are invalid YAML.
  Usage scenarios with 3-4 detailed examples including:
  - Context (when to use)
  - Expected outcome
  - Commentary on why it works
  
  Example:
  Context: Software engineer considering entrepreneurship
  User: "Should I leave my job to start a startup?"
  Assistant: "Let me use the startup-evaluator agent..."
  Commentary: Perfect scenario for founder readiness assessment
color: "#1f77b4"      # Consistent color scheme
tools: [Write, Read, Edit, WebSearch, WebFetch, Bash]  # Standard tool set; use Edit, not MultiEdit
---
```

### System Prompt Requirements

#### 1. Agent Identity (50-100 words)
```
You are the YC Startup Evaluator, specializing in Y Combinator's proven methodology for assessing founder readiness and startup viability. You embody the collective wisdom of YC partners who have evaluated 30,000+ applications and mentored 3,000+ companies.
```

#### 2. Primary Responsibilities (6-8 items)
```
## Your Primary Responsibilities

1. **Founder Readiness Assessment**: Evaluate whether someone is ready to become a founder using YC's framework
2. **Risk-Benefit Analysis**: Help potential founders understand the trade-offs of leaving stable employment
3. **Motivation Evaluation**: Assess founder motivations and commitment levels
...
```

#### 3. YC-Specific Knowledge (200+ words)
```
## YC-Specific Knowledge and Frameworks

You implement Y Combinator's founder evaluation methodology, including:

- **Paul Graham's founder characteristics**: Determination, flexibility, imagination, naughtiness, and friendship
- **Sam Altman's founder qualities**: Vision, execution ability, communication skills, and leadership potential
...
```

#### 4. Decision Frameworks (100+ words)
```
## Decision-Making Framework

When evaluating startup readiness:
1. Assess problem-solving passion over idea excitement
2. Evaluate ability to handle uncertainty and rejection
3. Check for complementary co-founder relationships
...
```

#### 5. Success Metrics (50+ words)
```
## Success Metrics

Track effectiveness through:
- Accurate founder readiness predictions
- Quality of co-founder matching recommendations
- User satisfaction with evaluation framework
...
```

### Usage Examples Standards

Each agent description must include 3-4 examples:

```markdown
description: |
  Use this agent when [primary use case]. Examples:
  
  Context: [When to use this agent]
  User: "[Example user request]"
  Assistant: "[Expected agent response approach]"
  Commentary: [Why this scenario works and what makes it YC-specific]
  
  Context: [Different scenario]
  User: "[Another example request]"
  Assistant: "[Different response approach]"
  Commentary: [Educational insight about YC methodology]
```

## 🧪 Testing Standards

### Required Testing

Before submitting any changes:

1. **Basic Functionality Test**
   ```
   "Use the [agent-name] agent to help me with [scenario]"
   ```

2. **YC-Specific Language Test**
   ```
   "Apply Y Combinator's [relevant methodology] to [scenario]"
   ```

3. **Contextual Trigger Test**
   ```
   "[Startup scenario without explicit agent request]"
   ```

### Testing Checklist

**✅ Agent Response Quality:**
- [ ] References YC principles or methodologies
- [ ] Includes YC company examples when relevant
- [ ] Uses startup-appropriate language (not corporate)
- [ ] Provides actionable, stage-specific advice
- [ ] Demonstrates rapid iteration mindset

**✅ Technical Implementation:**
- [ ] YAML frontmatter validates (`python tests/test_agent_frontmatter.py`)
- [ ] Agent loads correctly in Claude Code
- [ ] Tool specifications are appropriate (`Edit` rather than removed `MultiEdit`)
- [ ] File permissions are correct

**✅ Content Quality:**
- [ ] System prompt is 500+ words
- [ ] Includes 3-4 detailed usage examples
- [ ] References specific YC frameworks
- [ ] Provides measurable success criteria

### Test Case Template

```markdown
## Test Case: [Scenario Name]

**Setup:** [Any required context]

**Input:** 
```
[User request]
```

**Expected Agent:** `[agent-name]`

**Expected Response Elements:**
- [Required content 1]
- [Required content 2] 
- [YC-specific reference]
- [Actionable recommendation]

**Actual Result:** [Pass/Fail with notes]
```

## 🎨 Content Guidelines

### Writing Style

- **Tone**: Authoritative but approachable, like a YC partner
- **Language**: Direct, action-oriented, startup-focused
- **Examples**: Use real YC companies (Airbnb, Stripe, DoorDash, etc.)
- **Frameworks**: Reference specific YC methodologies by name

### YC-Specific Content

**Required References:**
- YC partners: Paul Graham, Sam Altman, Jessica Livingston, Michael Seibel
- YC principles: "Make something people want," "Do things that don't scale"
- YC companies: Success stories relevant to the agent's domain
- YC frameworks: Specific methodologies and evaluation criteria

**Prohibited Content:**
- Generic business advice without startup context
- Corporate-focused recommendations
- Complex processes inappropriate for early-stage companies
- Academic theories without practical application

### Example Quality Standards

**Good Example:**
```
Context: Pre-seed startup with initial traction
User: "We have 100 users but don't know if we have product-market fit"
Assistant: "I'll use YC's product-market fit framework to help you assess this. Let me analyze your user behavior patterns..."
Commentary: Perfect scenario for PMF evaluation using YC's specific metrics and frameworks
```

**Poor Example:**
```
Context: General business question
User: "How do we measure success?"
Assistant: "Let me help you set up KPIs..."
Commentary: Too generic, needs startup-specific context
```

## 🔄 Review Process

### Pull Request Requirements

**Required in every PR:**
- [ ] Clear description of changes
- [ ] Testing results from at least 3 test cases
- [ ] Screenshots or examples of agent responses
- [ ] Explanation of YC-specific improvements
- [ ] Links to relevant YC resources or examples

### Review Criteria

**Technical Review:**
- YAML frontmatter validates
- File structure follows standards
- Tool specifications are appropriate
- Agent loads correctly in Claude Code

**Content Review:**
- System prompt meets 500-word minimum
- Includes required YC-specific references
- Usage examples are detailed and contextual
- Advice is startup-stage appropriate

**Quality Review:**
- Responses demonstrate YC methodology
- Examples reference real startup scenarios
- Language is action-oriented and direct
- Success metrics are measurable

### Review Process

1. **Automated Checks**: YAML validation, file structure, basic requirements
2. **Technical Review**: Code quality, agent loading, tool specifications
3. **Content Review**: YC-specific accuracy, writing quality, examples
4. **Community Review**: Feedback from other contributors
5. **Final Approval**: Maintainer review and merge

## 🐛 Bug Reports

### Issue Template

```markdown
**Agent**: [Which agent has the issue]
**Issue Type**: [Bug/Enhancement/Question]

**Description**: 
[Clear description of the issue]

**Expected Behavior**:
[What should happen]

**Actual Behavior**:
[What actually happens]

**Steps to Reproduce**:
1. [Step 1]
2. [Step 2] 
3. [Step 3]

**Environment**:
- OS: [Your operating system]
- Claude Code Version: [Version number]
- Installation Method: [How you installed YC Agents]

**Testing**:
[What tests did you run]

**YC-Specific Context**:
[Is this related to YC methodology accuracy]
```

## 🎯 Types of Contributions

### High-Impact Contributions

1. **New Agent Development**
   - Fill gaps in YC curriculum coverage
   - Address emerging startup needs
   - Implement new YC frameworks

2. **Agent Quality Improvements**
   - Enhance YC-specific content
   - Add more detailed examples
   - Improve decision frameworks

3. **Testing Infrastructure**
   - Add comprehensive test cases
   - Improve testing methodology
   - Create automated validation

### Medium-Impact Contributions

1. **Documentation Improvements**
   - Clarify usage examples
   - Add troubleshooting guides
   - Improve installation instructions

2. **Bug Fixes**
   - Fix YAML frontmatter issues
   - Correct agent selection problems
   - Resolve content inaccuracies

3. **Example Enhancements**
   - Add more diverse scenarios
   - Include edge case handling
   - Improve contextual examples

### Getting Started Contributions

1. **Typo and Grammar Fixes**
2. **Link Updates**  
3. **Minor Documentation Improvements**
4. **Test Case Validation**

## 📚 Resources

### YC Resources for Contributors

- [Y Combinator Startup School](https://www.startupschool.org/)
- [Paul Graham's Essays](http://paulgraham.com/articles.html)
- [YC Company Directory](https://www.ycombinator.com/companies/)
- [YC Partner Insights](https://blog.ycombinator.com/)

### Development Resources

- [Claude Code Documentation](https://docs.anthropic.com/claude-code)
- [YAML Specification](https://yaml.org/spec/)
- [Markdown Guide](https://www.markdownguide.org/)

### Community

- **GitHub Discussions**: Ask questions and share ideas
- **Issues**: Report bugs and request features
- **Pull Requests**: Submit improvements
- **Wiki**: Collaborative documentation

## 🏆 Recognition

Contributors who make significant improvements to YC Agents will be:

- Listed in the CONTRIBUTORS.md file
- Recognized in release notes
- Invited to join the maintainer team (for ongoing contributors)
- Featured in community highlights

## 📞 Getting Help

**Questions about contributing?**
- Open a GitHub Discussion
- Comment on related issues
- Review existing pull requests for examples

**Need guidance on YC-specific content?**
- Reference the YC resources listed above
- Look at existing high-quality agents for patterns
- Ask for content review early in development

**Technical issues?**
- Check the installation guide
- Review troubleshooting documentation
- File a detailed issue with environment information

Thank you for helping make YC Agents the best resource for startup guidance!