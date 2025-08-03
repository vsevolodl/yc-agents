#!/bin/bash
set -e

# YC Agents Quick Install Script
echo "Installing Y Combinator Agents for Claude Code..."

# Check prerequisites
if ! command -v claude &> /dev/null; then
    echo "Warning: Claude Code CLI not found. Please install Claude Code first."
    echo "Continuing with installation - you can install Claude Code later."
fi

# Create agents directory
mkdir -p ~/.claude/agents

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Copy YC agents (yc- prefixes prevent conflicts with existing agents)
echo "Installing YC agents with namespace safety..."
cp -r "$SCRIPT_DIR/yc-foundation" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-product" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-growth" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-fundraising" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-operations" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-mentorship" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-market-intelligence" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-execution" ~/.claude/agents/
cp -r "$SCRIPT_DIR/yc-ai" ~/.claude/agents/

# Set permissions
chmod -R 755 ~/.claude/agents/yc-*

echo ""
echo "✅ YC Agents installed successfully!"
echo ""
echo "📊 Installed 27 agents across 9 categories:"
echo "   🏗️  yc-foundation (3 agents)"
echo "   🎯 yc-product (3 agents)" 
echo "   📈 yc-growth (3 agents)"
echo "   💰 yc-fundraising (3 agents)"
echo "   ⚙️  yc-operations (3 agents)"
echo "   🎓 yc-mentorship (3 agents)"
echo "   🔍 yc-market-intelligence (3 agents)"
echo "   ⚡ yc-execution (3 agents)"
echo "   🤖 yc-ai (3 agents)"
echo ""
echo "🔄 Restart Claude Code to load the new agents."
echo ""
echo "🧪 Test your installation with:"
echo "   \"Use Y Combinator's methodology to help me validate my startup idea\""
echo ""
echo "📚 Documentation: https://github.com/your-username/yc-agents"
echo ""
echo "🎯 Ready to build the next unicorn with YC's proven methodologies!"