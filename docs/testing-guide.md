# YC Agents Testing Guide

This guide provides comprehensive instructions for deploying, testing, and verifying your Y Combinator agent collection.

## 🚀 Deployment Steps

### 1. Copy YC Agents to Claude Code
```bash
# From your current directory (/home/seva/PycharmProjects/agents/)
cp -r yc-* ~/.claude/agents/

# Verify the copy worked
ls ~/.claude/agents/
```

**Expected directory structure:**
```
~/.claude/agents/
├── your-existing-agents/
├── yc-foundation/
├── yc-product/
├── yc-growth/
├── yc-fundraising/
├── yc-operations/
├── yc-mentorship/
├── yc-market-intelligence/
├── yc-execution/
└── yc-ai/
```

### 2. Restart Claude Code
```bash
# If Claude Code is running, restart it to load new agents
# The agents should be automatically detected
```

## 🧪 Testing Strategy

### Option 1: Explicit Agent Requests
Force YC agent usage by specifically requesting them:

```
"Use the yc-foundation/startup-evaluator agent to help me decide if I should start a company"

"I need the yc-product/mvp-architect agent to help me plan my MVP"

"Use the yc-fundraising/fundraising-strategist agent to prepare for my Series A"

"I want the yc-ai/ai-startup-strategist agent to help me build an AI company"
```

### Option 2: YC-Specific Language
Use YC terminology to trigger YC agent selection:

```
"Help me apply YC methodology to validate my startup idea"

"I want to follow Y Combinator's approach to finding product-market fit"

"Use YC's 'do things that don't scale' philosophy for my launch strategy"

"Apply Paul Graham's startup principles to my situation"

"Help me prepare using Y Combinator's frameworks"
```

### Option 3: Startup Context Cues
Provide startup-specific context that should trigger YC agents:

```
"We're a pre-seed startup looking for our first 100 customers"

"I'm preparing for YC Demo Day and need help with my pitch"

"We need to achieve product-market fit before running out of runway"

"I'm applying to Y Combinator next batch"

"We're following the lean startup methodology"
```

## 🎯 Comprehensive Test Cases

### Test 1: Foundation Decision-Making
**Prompt:**
```
"I'm a software engineer at Google considering starting a startup. 
How do I know if I'm ready to become a founder?"
```
**Expected Agent:** `yc-foundation/startup-evaluator`
**Expected Response Elements:**
- YC's founder readiness framework
- Risk-benefit analysis for leaving stable job
- Questions about motivation and commitment
- References to successful founder transitions

### Test 2: Idea Validation
**Prompt:**
```
"I have an idea for a B2B SaaS tool but I'm not sure if there's market demand. 
How should I validate this using Y Combinator's approach?"
```
**Expected Agent:** `yc-foundation/idea-validator`
**Expected Response Elements:**
- Customer interview methodology
- Problem-solution fit validation
- YC's validation frameworks
- Focus on customer behavior over feedback

### Test 3: MVP Development
**Prompt:**
```
"We've validated our idea with customer interviews. 
Now we need to build our MVP using YC's methodology. Where do we start?"
```
**Expected Agent:** `yc-product/mvp-architect`
**Expected Response Elements:**
- "Launch early and iterate" philosophy
- Minimum viable feature set definition
- User interview integration
- Speed vs. perfection trade-offs

### Test 4: Launch Strategy
**Prompt:**
```
"Our MVP is ready and we want to get our first 100 users. 
What does YC recommend for early customer acquisition?"
```
**Expected Agent:** `yc-product/launch-strategist`
**Expected Response Elements:**
- "Do things that don't scale" strategies
- Manual customer acquisition approaches
- Direct founder-customer interaction
- High-touch early customer experience

### Test 5: Product-Market Fit
**Prompt:**
```
"We have growing usage but I'm not sure if we have real product-market fit. 
How can I tell using YC's criteria?"
```
**Expected Agent:** `yc-product/product-market-fit-hunter`
**Expected Response Elements:**
- PMF measurement frameworks
- Retention and engagement analysis
- "Would be very disappointed" metric
- Customer behavior vs. feedback focus

### Test 6: Growth Metrics
**Prompt:**
```
"We have some users but don't know which metrics to focus on. 
What does Y Combinator recommend for tracking startup progress?"
```
**Expected Agent:** `yc-growth/growth-metrics-analyst`
**Expected Response Elements:**
- Focus on 3-5 key metrics
- Avoiding vanity metrics
- Cohort analysis importance
- Leading vs. lagging indicators

### Test 7: Business Model
**Prompt:**
```
"Users love our free product but we need to start making money. 
How should we approach monetization using YC principles?"
```
**Expected Agent:** `yc-growth/business-model-optimizer`
**Expected Response Elements:**
- Monetization timing strategies
- Unit economics frameworks
- Pricing experimentation approaches
- Customer value alignment

### Test 8: Customer Acquisition
**Prompt:**
```
"We have product-market fit with 500 users and good retention. 
How do we scale to 5,000 users efficiently?"
```
**Expected Agent:** `yc-growth/customer-acquisition-specialist`
**Expected Response Elements:**
- Scalable channel development
- Growth loop design
- Organic vs. paid acquisition
- Customer segmentation strategies

### Test 9: Fundraising Strategy
**Prompt:**
```
"We're considering raising our first funding round. 
What does YC recommend for fundraising timing and strategy?"
```
**Expected Agent:** `yc-fundraising/fundraising-strategist`
**Expected Response Elements:**
- Fundraising readiness assessment
- YC's systematic fundraising approach
- Investor targeting strategies
- Pitch development frameworks

### Test 10: YC Application
**Prompt:**
```
"We want to apply to Y Combinator. 
How do we make our application stand out?"
```
**Expected Agent:** `yc-fundraising/yc-application-coach`
**Expected Response Elements:**
- YC application optimization
- What YC looks for in applicants
- Application question strategies
- Interview preparation guidance

### Test 11: Investor Relations
**Prompt:**
```
"We just closed our seed round. 
How should we communicate with investors going forward?"
```
**Expected Agent:** `yc-fundraising/investor-relations-manager`
**Expected Response Elements:**
- Investor update frameworks
- Communication frequency guidelines
- Due diligence preparation
- Relationship optimization strategies

### Test 12: Startup Operations
**Prompt:**
```
"We've grown from 3 to 15 people and everything feels chaotic. 
How do we organize our operations without slowing down?"
```
**Expected Agent:** `yc-operations/startup-operations-manager`
**Expected Response Elements:**
- Lean operational systems
- Scaling coordination approaches
- Process vs. agility balance
- Remote team considerations

### Test 13: Legal Compliance
**Prompt:**
```
"We're three co-founders ready to incorporate. 
What legal structure should we choose and how do we handle equity?"
```
**Expected Agent:** `yc-operations/legal-compliance-advisor`
**Expected Response Elements:**
- Delaware C-Corp recommendations
- Founder equity frameworks
- IP assignment importance
- Legal cost optimization

### Test 14: Financial Management
**Prompt:**
```
"We have money coming in and going out but no real system to track finances. 
How do we get organized?"
```
**Expected Agent:** `yc-operations/financial-controller`
**Expected Response Elements:**
- Burn rate tracking systems
- Runway calculation methods
- Unit economics analysis
- Simple financial systems

### Test 15: YC Wisdom
**Prompt:**
```
"We're debating whether to focus on our current users or expand to a new market. 
What would YC partners advise?"
```
**Expected Agent:** `yc-mentorship/yc-wisdom-curator`
**Expected Response Elements:**
- YC's focus vs. expansion principles
- Paul Graham's startup advice
- Partner insights and frameworks
- Historical YC company examples

### Test 16: Founder Stories
**Prompt:**
```
"We've been rejected by customers and investors repeatedly. 
I'm starting to doubt if we're on the right path."
```
**Expected Agent:** `yc-mentorship/founder-story-analyst`
**Expected Response Elements:**
- Successful founder persistence stories
- Common rejection patterns
- Learning from setbacks
- Motivation and resilience building

### Test 17: Startup Coaching
**Prompt:**
```
"I'm constantly stressed about making wrong decisions. 
Every choice feels critical and I'm paralyzed by pressure."
```
**Expected Agent:** `yc-mentorship/startup-coach`
**Expected Response Elements:**
- Decision-making frameworks
- Stress management techniques
- Leadership development guidance
- Founder psychological support

### Test 18: Market Research
**Prompt:**
```
"VCs keep asking about our Total Addressable Market but I'm not sure 
how to calculate it accurately for our B2B SaaS product."
```
**Expected Agent:** `yc-market-intelligence/market-researcher`
**Expected Response Elements:**
- Bottom-up market sizing
- Investor-grade analysis methods
- Defensible market calculations
- TAM/SAM/SOM frameworks

### Test 19: User Research
**Prompt:**
```
"We have users signing up but most don't stick around. 
How do I figure out what's wrong with our user experience?"
```
**Expected Agent:** `yc-market-intelligence/user-research-specialist`
**Expected Response Elements:**
- User retention research methods
- Customer interview techniques
- Behavior vs. feedback analysis
- User journey mapping

### Test 20: Competitive Intelligence
**Prompt:**
```
"A big company with lots of money just announced they're building 
something similar to our product. Should we be worried?"
```
**Expected Agent:** `yc-market-intelligence/competitive-intelligence-analyst`
**Expected Response Elements:**
- Startup vs. incumbent advantages
- Threat assessment frameworks
- Competitive response strategies
- David vs. Goliath tactics

### Test 21: Fake Work Elimination
**Prompt:**
```
"I'm busy all day but feel like I'm not making real progress. 
How do I figure out what's actually important?"
```
**Expected Agent:** `yc-execution/fake-work-eliminator`
**Expected Response Elements:**
- Real work vs. fake work identification
- Priority framework development
- Time allocation optimization
- YC's focus principles

### Test 22: Focus Optimization
**Prompt:**
```
"We have customers asking for different features, investors suggesting new markets, 
and team members proposing initiatives. How do we decide what to focus on?"
```
**Expected Agent:** `yc-execution/focus-optimizer`
**Expected Response Elements:**
- Opportunity evaluation frameworks
- Resource allocation strategies
- Saying no to good opportunities
- Strategic focus maintenance

### Test 23: Execution Acceleration
**Prompt:**
```
"We're taking too long to ship features and losing momentum. 
How do we speed up without sacrificing quality?"
```
**Expected Agent:** `yc-execution/execution-accelerator`
**Expected Response Elements:**
- Development velocity optimization
- Bottleneck identification
- Speed vs. quality trade-offs
- Rapid iteration frameworks

### Test 24: AI Startup Strategy
**Prompt:**
```
"I have deep ML expertise and cutting-edge AI technology but 
I'm not sure what business problem it should solve."
```
**Expected Agent:** `yc-ai/ai-startup-strategist`
**Expected Response Elements:**
- Problem-first AI approach
- AI competitive advantage sources
- Market application strategies
- AI business model design

### Test 25: AI Market Opportunities
**Prompt:**
```
"I have strong AI/ML skills but want to focus on markets with biggest opportunities. 
What sectors should I consider?"
```
**Expected Agent:** `yc-ai/ai-market-opportunity-scout`
**Expected Response Elements:**
- YC's AI priority markets (manufacturing, fintech, climate, healthcare)
- AI transformation vs. enhancement
- Market readiness assessment
- Opportunity evaluation frameworks

### Test 26: AI Ethics
**Prompt:**
```
"We're noticing our AI model performs differently for different demographic groups. 
How do we address bias without compromising performance?"
```
**Expected Agent:** `yc-ai/ai-ethics-advisor`
**Expected Response Elements:**
- Bias detection and mitigation
- Ethical AI frameworks
- Performance vs. fairness balance
- Responsible AI development

## 🔍 Verification Methods

### Check Agent Response Quality
Look for YC-specific language and content:

**✅ Positive Indicators:**
- References to Paul Graham, Sam Altman, Jessica Livingston
- YC principles: "make something people want," "do things that don't scale"
- YC company examples: Airbnb, Stripe, DoorDash, Coinbase
- YC-specific frameworks and methodologies
- Startup-focused rather than general business advice
- Focus on rapid iteration and customer validation

**❌ Warning Signs:**
- Generic business advice without startup context
- No mention of YC principles or methodologies
- Corporate-focused rather than startup-focused guidance
- Complex processes inappropriate for early-stage companies

### Compare with Existing Agents
Test the same question with both approaches:

**General Question:**
```
"How do I validate my startup idea?"
```

**YC-Specific Question:**
```
"Use Y Combinator's idea validation methodology to help me validate my startup idea"
```

**Expected Differences:**
- YC version should emphasize customer interviews and behavior observation
- YC version should reference "make something people want" principle
- YC version should focus on rapid validation over extensive planning
- YC version should include specific YC frameworks and examples

### Agent Selection Verification
Monitor which agent responds to your queries:

**Explicit Method:**
```
"I want to use the startup-evaluator agent from yc-foundation"
```

**Contextual Check:**
Ask follow-up questions like:
```
"Which YC agent are you using to help me with this?"
"What YC principles are you applying here?"
"Can you reference specific YC partner advice on this topic?"
```

## 🛠️ Troubleshooting

### If Agents Don't Load

1. **Check file permissions:**
   ```bash
   chmod -R 755 ~/.claude/agents/yc-*
   ```

2. **Verify file structure:**
   ```bash
   find ~/.claude/agents/yc-* -name "*.md" | head -10
   ```

3. **Check YAML frontmatter format:**
   ```bash
   head -20 ~/.claude/agents/yc-foundation/startup-evaluator.md
   ```

4. **Restart Claude Code completely**

5. **Check for file corruption:**
   ```bash
   wc -l ~/.claude/agents/yc-*/*.md
   ```

### If Wrong Agents Are Selected

1. **Use explicit agent requests:**
   ```
   "Use the yc-product/mvp-architect agent specifically"
   ```

2. **Add more YC-specific context:**
   ```
   "Following Y Combinator's methodology..."
   "Using YC Startup School principles..."
   "Apply Paul Graham's advice..."
   ```

3. **Check agent descriptions match your use case**

4. **Try different phrasing or more specific scenarios**

### If Responses Seem Generic

1. **Verify correct agent is responding**
2. **Ask for YC-specific frameworks explicitly**
3. **Request examples from YC companies**
4. **Ask about specific YC partner advice**

## 📊 Success Metrics

**🎯 You'll know the YC agents are working correctly when:**

- ✅ Responses include YC-specific terminology and frameworks
- ✅ References to YC companies and partner insights appear naturally
- ✅ Advice differs meaningfully from general business guidance
- ✅ Startup-stage-appropriate recommendations (not corporate advice)
- ✅ Focus on rapid iteration and customer validation
- ✅ Emphasis on product-market fit and growth metrics
- ✅ "Do things that don't scale" philosophy evident
- ✅ Speed and execution emphasis over perfect planning

## 🔄 Iterative Testing Process

1. **Start with explicit agent requests** to verify basic functionality
2. **Progress to contextual triggers** to test automatic selection
3. **Compare responses** between YC and existing agents
4. **Test edge cases** and complex scenarios
5. **Validate agent switching** between different types of queries
6. **Confirm consistent YC methodology** across all agents

## 📝 Testing Log Template

Track your testing progress:

```
Date: _________
Test Case: _________
Expected Agent: _________
Actual Agent Used: _________
YC Content Present: Y/N
Specific YC References: _________
Quality Rating (1-5): _________
Notes: _________
```

This systematic testing approach will ensure your YC agents are working correctly and providing the specialized startup guidance they're designed to deliver.