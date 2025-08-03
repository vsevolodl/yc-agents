# YC Agents Installation Guide

Complete installation instructions for setting up Y Combinator Agents with Claude Code.

## Prerequisites

- **Claude Code CLI** installed and configured
- **Git** (for cloning the repository)
- **Basic terminal/command line knowledge**
- **File system access** to create directories and copy files

### Verify Claude Code Installation

```bash
# Check if Claude Code is installed
claude --version

# Check if agents directory exists
ls ~/.claude/agents/ 2>/dev/null || echo "Agents directory not found - will be created"
```

## Installation Methods

### Method 1: Quick Install Script (Recommended)

```bash
# Download and run the installation script
curl -sSL https://raw.githubusercontent.com/your-username/yc-agents/main/install.sh | bash
```

**What the script does:**
1. Clones the YC Agents repository
2. Creates necessary directories
3. Copies agents to the correct location
4. Sets proper file permissions
5. Verifies installation

### Method 2: Manual Git Clone

```bash
# Clone the repository
git clone https://github.com/your-username/yc-agents.git

# Navigate to the repository
cd yc-agents

# Create Claude agents directory if it doesn't exist
mkdir -p ~/.claude/agents

# Copy all agent directories
cp -r foundation/ ~/.claude/agents/
cp -r product/ ~/.claude/agents/
cp -r growth/ ~/.claude/agents/
cp -r fundraising/ ~/.claude/agents/
cp -r operations/ ~/.claude/agents/
cp -r mentorship/ ~/.claude/agents/
cp -r market-intelligence/ ~/.claude/agents/
cp -r execution/ ~/.claude/agents/
cp -r ai/ ~/.claude/agents/

# Set proper permissions
chmod -R 755 ~/.claude/agents/

# Clean up
cd .. && rm -rf yc-agents
```

### Method 3: Download and Extract

If you don't have Git installed:

1. **Download**: Go to https://github.com/your-username/yc-agents/archive/main.zip
2. **Extract**: Unzip the downloaded file
3. **Copy**: Navigate to the extracted folder and copy agent directories to `~/.claude/agents/`
4. **Permissions**: Run `chmod -R 755 ~/.claude/agents/`

## Step-by-Step Manual Installation

### Step 1: Prepare Directory Structure

```bash
# Create the Claude agents directory
mkdir -p ~/.claude/agents

# Verify directory exists
ls -la ~/.claude/agents/
```

### Step 2: Download YC Agents

```bash
# Option A: Git clone
git clone https://github.com/your-username/yc-agents.git /tmp/yc-agents

# Option B: Download ZIP (if no Git)
# Download from GitHub and extract to /tmp/yc-agents
```

### Step 3: Copy Agent Directories

```bash
# Navigate to download location
cd /tmp/yc-agents

# Copy each agent category
cp -r foundation ~/.claude/agents/
cp -r product ~/.claude/agents/
cp -r growth ~/.claude/agents/
cp -r fundraising ~/.claude/agents/
cp -r operations ~/.claude/agents/
cp -r mentorship ~/.claude/agents/
cp -r market-intelligence ~/.claude/agents/
cp -r execution ~/.claude/agents/
cp -r ai ~/.claude/agents/
```

### Step 4: Set Permissions

```bash
# Set correct permissions for all agent files
chmod -R 755 ~/.claude/agents/

# Verify permissions
ls -la ~/.claude/agents/
```

### Step 5: Copy Template Files (Optional)

```bash
# Copy CLAUDE.md template to your project
cp CLAUDE-template.md ~/your-project/CLAUDE.md

# Edit the template for your specific project needs
nano ~/your-project/CLAUDE.md
```

## Verification Steps

### Basic Verification

```bash
# Check that agent directories exist
ls ~/.claude/agents/ | grep -E "(foundation|product|growth|fundraising|operations|mentorship|market-intelligence|execution|ai)"

# Count total YC agent files (should be 27)
find ~/.claude/agents/ -name "*.md" | grep -E "(foundation|product|growth|fundraising|operations|mentorship|market-intelligence|execution|ai)" | wc -l

# Check file permissions
ls -la ~/.claude/agents/foundation/
```

### Agent File Verification

```bash
# Verify YAML frontmatter in sample agent
head -20 ~/.claude/agents/foundation/startup-evaluator.md

# Check file sizes (should not be empty)
find ~/.claude/agents/ -name "*.md" -size 0

# Verify agent structure
for dir in foundation product growth fundraising operations mentorship market-intelligence execution ai; do
  echo "=== $dir ===" 
  ls ~/.claude/agents/$dir/
done
```

### Expected Directory Structure

After installation, your `~/.claude/agents/` directory should look like:

```
~/.claude/agents/
├── [your existing agents]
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
└── ai/
    ├── ai-startup-strategist.md
    ├── ai-market-opportunity-scout.md
    └── ai-ethics-advisor.md
```

## Test Installation

### Restart Claude Code

```bash
# If Claude Code is running, restart it to load new agents
# (Method depends on how you're running Claude Code)
```

### Quick Test

Open Claude Code and try:

```
"Use Y Combinator's methodology to help me validate my startup idea"
```

**Expected Response:**
- Should reference YC-specific frameworks
- May mention the `idea-validator` agent
- Include customer interview methodologies
- Reference YC principles like "make something people want"

### Comprehensive Test

Run through the test cases in the main README or testing guide:

```
"I'm a software engineer considering starting a startup. How do I know if I'm ready to become a founder?"
```

**Expected:**
- `startup-evaluator` agent activation
- YC founder readiness framework
- References to successful founder transitions

## Troubleshooting

### Common Issues

#### Issue: Agents not loading
```bash
# Check file permissions
chmod -R 755 ~/.claude/agents/

# Verify Claude agents directory exists
ls -la ~/.claude/agents/

# Restart Claude Code completely
```

#### Issue: Wrong directory structure
```bash
# Verify directory structure matches expected layout
find ~/.claude/agents/ -type d | sort

# Check for any nested or misplaced directories
find ~/.claude/agents/ -name "*.md" | head -10
```

#### Issue: File corruption or incomplete copy
```bash
# Check file sizes
find ~/.claude/agents/ -name "*.md" -exec wc -l {} \; | sort -n

# Verify YAML frontmatter
head -10 ~/.claude/agents/foundation/startup-evaluator.md

# Re-download and copy if needed
rm -rf ~/.claude/agents/{foundation,product,growth,fundraising,operations,mentorship,market-intelligence,execution,ai}
# Then repeat installation steps
```

#### Issue: Permission denied errors
```bash
# Fix permissions
chmod -R 755 ~/.claude/agents/

# Check ownership
ls -la ~/.claude/agents/

# Fix ownership if needed (replace 'username' with your username)
chown -R username:username ~/.claude/agents/
```

### Platform-Specific Notes

#### Windows (Git Bash/WSL)
```bash
# Use forward slashes in paths
mkdir -p ~/.claude/agents
cp -r foundation/ ~/.claude/agents/

# Windows file permissions may work differently
# Ensure files are readable by Claude Code
```

#### macOS
```bash
# Standard Unix commands work
# May need to allow Claude Code access to files in System Preferences
```

#### Linux
```bash
# Standard Unix commands
# May need to check SELinux or AppArmor policies if applicable
```

## Advanced Installation Options

### Custom Installation Directory

If you want to install to a custom directory:

```bash
# Set custom directory
CLAUDE_AGENTS_DIR="/custom/path/to/agents"
mkdir -p "$CLAUDE_AGENTS_DIR"

# Copy agents to custom directory
cp -r foundation/ "$CLAUDE_AGENTS_DIR/"
# ... repeat for other directories

# Update Claude Code configuration to use custom directory
# (Refer to Claude Code documentation for configuration options)
```

### Selective Agent Installation

Install only specific agent categories:

```bash
# Install only foundation and product agents
cp -r foundation/ ~/.claude/agents/
cp -r product/ ~/.claude/agents/

# Skip other categories based on your needs
```

### Development Installation

For contributing to YC Agents:

```bash
# Clone with development intent
git clone https://github.com/your-username/yc-agents.git ~/development/yc-agents

# Create symlinks instead of copying (for development)
ln -s ~/development/yc-agents/foundation ~/.claude/agents/foundation
ln -s ~/development/yc-agents/product ~/.claude/agents/product
# ... repeat for other directories

# This allows you to edit agents and see changes immediately
```

## Uninstallation

To remove YC Agents:

```bash
# Remove all YC agent directories
rm -rf ~/.claude/agents/{foundation,product,growth,fundraising,operations,mentorship,market-intelligence,execution,ai}

# Verify removal
ls ~/.claude/agents/

# Restart Claude Code to complete removal
```

## Getting Help

If you encounter issues:

1. **Check the troubleshooting section** above
2. **Verify prerequisites** are met
3. **Check file permissions** and directory structure
4. **Review installation logs** for error messages
5. **File an issue** on the GitHub repository with:
   - Your operating system
   - Claude Code version
   - Installation method used
   - Error messages or unexpected behavior
   - Output of verification commands

## Next Steps

After successful installation:

1. **Test your installation** using the examples in the README
2. **Review the usage guide** for detailed examples
3. **Customize CLAUDE.md** template for your projects
4. **Explore the testing guide** for comprehensive testing
5. **Join the community** to share experiences and improvements