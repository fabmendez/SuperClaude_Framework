# PLANNING.md

This file contains the architecture, design principles, and absolute rules for SuperClaude Framework development.

## 🏗️ Architecture Overview

SuperClaude Framework is a **meta-programming configuration framework** that transforms Claude Code into a structured development platform through:

1. **Dual-Language Architecture**:
   - **TypeScript Plugins**: Project-local detection for Claude Code integration
   - **Python Package**: Pytest plugin with CLI tools for testing and automation

2. **Three Core Plugins**:
   - **PM Agent**: Confidence-driven orchestration (≥90% threshold)
   - **Research**: Deep web research with adaptive planning
   - **Index**: Repository indexing with 94% token reduction

3. **Plugin Distribution Model**:
   - **Source**: `plugins/superclaude/` (agents, commands, hooks, skills)
   - **Build**: `dist/plugins/superclaude/` (generated artefacts)
   - **Project-Local**: `.claude-plugin/` in root (auto-detection)
   - **Distribution**: `../SuperClaude_Plugin` (marketplace package)

## 🎯 Design Principles

### 1. Evidence-Based Development
**NEVER guess** - always verify with official documentation (Context7 MCP, WebFetch, WebSearch) before implementation.

### 2. Confidence-First Implementation
Check confidence BEFORE starting work:
- **≥90%**: Proceed with implementation
- **70-89%**: Present alternatives, ask clarifying questions
- **<70%**: Stop and gather more information

**ROI**: Spend 100-200 tokens on confidence checks to save 5,000-50,000 tokens on wrong-direction work.

### 3. Parallel-First Execution
Use **Wave → Checkpoint → Wave** pattern for 3.5x faster execution:
```
[Read files in parallel] → Analyze → [Edit files in parallel]
```

### 4. Token Efficiency Budget
- **Simple** (typo fix): 200 tokens
- **Medium** (bug fix): 1,000 tokens
- **Complex** (new feature): 2,500 tokens

### 5. Zero-Footprint Philosophy
- **No global installations** - project-local plugin detection only
- **No manual configuration** - auto-activation via SessionStart hook
- **Hot reload support** - edit source → save → instant reflection

## 📋 Absolute Rules

### Python Environment
**CRITICAL**: Always use **UV** for Python operations. NEVER use `python -m`, `pip install`, or `python script.py` directly.

```bash
# ✅ CORRECT
uv run pytest
uv pip install package
uv run python script.py

# ❌ WRONG
python -m pytest
pip install package
python script.py
```

### Git Workflow
**Branch structure**: `master` (production) ← `integration` (testing) ← `feature/*`, `fix/*`, `docs/*`

**Standard workflow**:
1. Create branch from `integration`: `git checkout -b feature/your-feature`
2. Develop with tests: `uv run pytest`
3. Commit with conventional commits: `feat:`, `fix:`, `docs:`, etc.
4. Merge to `integration` → validate → merge to `master`

### Plugin Development
**NEVER edit** `dist/` or `../SuperClaude_Plugin` directly. Always:
1. Edit source in `plugins/superclaude/`
2. Run `make build-plugin` to generate artefacts
3. Optionally `make sync-plugin-repo` to sync to distribution

### File Paths
All plugin asset paths in manifests must be **relative to project root**:
- ✅ `plugins/superclaude/commands/agent.md`
- ❌ `commands/agent.md`
- ❌ `./commands/agent.md`

### Documentation
**Three critical files** must be maintained:
- **PLANNING.md** (this file): Architecture and principles
- **TASK.md**: Current tasks and priorities
- **KNOWLEDGE.md**: Accumulated insights and troubleshooting

## 🔧 Component Architecture

### PM Agent (src/superclaude/pm_agent/)
**Three core patterns**:
1. **ConfidenceChecker** (`confidence.py`): Pre-execution assessment
2. **SelfCheckProtocol** (`self_check.py`): Post-implementation validation
3. **ReflexionPattern** (`reflexion.py`): Error learning and prevention

### Execution System (src/superclaude/execution/)
- **Parallel execution** (`parallel.py`): Wave-based parallelism
- **Reflection** (`reflection.py`): Self-analysis and improvement
- **Self-correction** (`self_correction.py`): Automatic error recovery

### Plugin System (plugins/superclaude/)
- **Commands**: `/pm`, `/research`, `/index-repo`
- **Agents**: `deep-research`, `repo-index`, `self-review`
- **Hooks**: SessionStart auto-activation
- **Skills**: `confidence-check` for pre-execution validation

## 📊 Quality Standards

### Testing Requirements
- **Unit tests**: All core functionality in `tests/unit/`
- **Integration tests**: Cross-component workflows in `tests/integration/`
- **Coverage**: Minimum 80% code coverage
- **Markers**: Use `@pytest.mark.{unit,integration,confidence_check,self_check,reflexion}`

### Code Quality
```bash
make lint      # Pass all ruff checks
make format    # Auto-format with ruff
make test      # All tests pass
make doctor    # Health check passes
```

### Documentation Standards
- **README.md**: User-facing guide with quick start
- **CLAUDE.md**: AI assistant instructions (auto-loaded)
- **docs/**: Comprehensive guides (user, developer, reference)
- **Inline comments**: Why, not what - focus on reasoning

## 🚫 Anti-Patterns to Avoid

1. **Guessing paths or APIs** - Always verify with documentation
2. **Sequential execution when parallel is possible** - Use Wave pattern
3. **Creating new files unnecessarily** - Always prefer editing existing
4. **Skipping confidence checks** - Always assess before implementing
5. **Committing without testing** - Run `uv run pytest` first
6. **Using python/pip directly** - Always use UV
7. **Editing generated files** - Only edit source, then rebuild

## 🔄 Development Workflow

### Standard Development Cycle
```bash
# 1. Setup (once)
make install

# 2. Development loop
# - Edit source files
# - Run tests: uv run pytest
# - Format: make format
# - Lint: make lint

# 3. Plugin development
# - Edit: plugins/superclaude/*
# - Build: make build-plugin
# - Verify: .claude-plugin/ updated

# 4. Commit
git add .
git commit -m "feat: description"

# 5. Validate
make verify
```

### Build System Flow
```
plugins/superclaude/          (source)
    ↓ [make build-plugin]
dist/plugins/superclaude/     (generated)
    ↓ [copy .claude-plugin/]
.claude-plugin/               (project-local detection)
    ↓ [make sync-plugin-repo]
../SuperClaude_Plugin/        (distribution package)
```

## 🎓 Key Concepts

### Project-Local Plugin Detection
Claude Code auto-detects `.claude-plugin/plugin.json` in the working directory. No global installation needed.

### Confidence-Driven Development
Pre-execution confidence assessment prevents wrong-direction work:
- Confidence ≥90% → ROI: 25x to 250x token savings
- Confidence 70-89% → Present alternatives
- Confidence <70% → Gather more information

### MCP Server Integration
SuperClaude integrates with 8 MCP servers via **airis-mcp-gateway**:
- **High Priority**: Tavily (search), Context7 (docs), Sequential (reasoning), Serena (persistence)
- **Optional**: Playwright, Magic, Chrome DevTools, Mindbase

### Token Budget Management
Complexity-based budget allocation:
- Simple: 200 tokens (typos, formatting)
- Medium: 1,000 tokens (bug fixes, refactoring)
- Complex: 2,500 tokens (new features, architecture)

## 📖 Reference Documentation

- **README.md**: User quick start and feature overview
- **CLAUDE.md**: AI assistant development guide
- **TASK.md**: Current priorities and backlog
- **KNOWLEDGE.md**: Insights and troubleshooting
- **docs/**: Comprehensive documentation tree

---

**Remember**: Always read PLANNING.md at session start to ensure alignment with project architecture and principles.
