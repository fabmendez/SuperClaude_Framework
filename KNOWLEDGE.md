# KNOWLEDGE.md

This file contains accumulated insights, best practices, and troubleshooting guidance for SuperClaude Framework development.

## 🧠 Key Insights

### Plugin Architecture Understanding

1. **Project-Local Detection Flow**:
   ```
   Claude Code starts in directory
   → Looks for .claude-plugin/plugin.json
   → Reads plugin manifest
   → Resolves asset paths relative to project root
   → Loads commands, agents, hooks, skills
   ```

2. **Build System Flow**:
   ```
   plugins/superclaude/manifest/*.json    (metadata & templates)
   plugins/superclaude/{commands,agents}  (source files)
        ↓
   scripts/build_superclaude_plugin.py    (build script)
        ↓
   dist/plugins/superclaude/              (generated artefacts)
   dist/plugins/superclaude/.claude-plugin/ (manifests)
        ↓
   .claude-plugin/                        (copy to project root)
   ```

3. **Path Resolution**:
   - All paths in `plugin.json` are relative to project root
   - Paths like `plugins/superclaude/commands/agent.md` work correctly
   - Paths like `commands/agent.md` would fail (not found)

### Python Package Integration

1. **Pytest Plugin Auto-Discovery**:
   - Registered via `pyproject.toml` entry point: `[project.entry-points.pytest11]`
   - Auto-loaded after `uv pip install -e ".[dev]"`
   - Provides fixtures: `confidence_checker`, `self_check_protocol`, `reflexion_pattern`

2. **UV vs pip/python**:
   - **Why UV?**: Faster dependency resolution, better isolation, modern tooling
   - **Critical Rule**: NEVER use `pip` or `python -m` directly
   - **All operations**: `uv run pytest`, `uv pip install`, `uv run python`

### Confidence-Driven Development

1. **Pre-execution Confidence Assessment**:
   - **Purpose**: Prevent wrong-direction work (ROI: 25-250x)
   - **Thresholds**:
     - ≥90%: Green light, proceed
     - 70-89%: Yellow flag, present alternatives
     - <70%: Red flag, stop and gather information

2. **When to Check Confidence**:
   - Before implementing new features
   - Before refactoring significant code
   - When documentation is unclear
   - When multiple approaches exist

3. **Confidence Sources**:
   - Official documentation (Context7 MCP)
   - Working code examples (GitHub search)
   - Test cases and specifications
   - Architecture documentation (PLANNING.md)

## 🔧 Troubleshooting Guide

### Plugin Not Loading

**Symptom**: Commands like `/pm`, `/research`, `/index-repo` not available

**Diagnosis**:
```bash
# 1. Check if .claude-plugin/ exists in project root
ls -la .claude-plugin/

# 2. Verify plugin.json is valid JSON
cat .claude-plugin/plugin.json | python -m json.tool

# 3. Check if asset files exist
ls -l plugins/superclaude/commands/
ls -l plugins/superclaude/agents/
```

**Solutions**:
1. **Missing .claude-plugin/**: Run `make build-plugin` then copy to root
2. **Invalid JSON**: Fix syntax errors in manifest templates
3. **Missing assets**: Ensure source files exist in `plugins/superclaude/`
4. **Wrong directory**: Start Claude Code from project root, not subdirectory

### Build Script Fails

**Symptom**: `make build-plugin` fails with FileNotFoundError

**Common Causes**:
1. **Missing manifest files**:
   ```bash
   # Check if manifest directory exists
   ls -la plugins/superclaude/manifest/
   # Should contain: metadata.json, plugin.template.json, marketplace.template.json
   ```

2. **Missing VERSION file**:
   ```bash
   # Check VERSION file exists
   cat VERSION
   # Should contain version number like "4.1.6"
   ```

3. **Invalid JSON in metadata**:
   ```bash
   # Validate metadata.json
   python -c "import json; json.load(open('plugins/superclaude/manifest/metadata.json'))"
   ```

**Solutions**:
- Ensure all required files exist
- Validate JSON syntax
- Check file permissions (should be readable)

### Tests Not Running

**Symptom**: `uv run pytest` fails or doesn't discover tests

**Diagnosis**:
```bash
# 1. Check pytest plugin is loaded
uv run pytest --trace-config | grep superclaude

# 2. Check test discovery
uv run pytest --collect-only

# 3. Verify installation
uv pip list | grep superclaude
```

**Solutions**:
1. **Plugin not installed**: Run `make install`
2. **Wrong directory**: Run from project root
3. **Import errors**: Check dependencies with `uv pip list`
4. **Test file naming**: Ensure files match pattern `test_*.py`

### UV Command Not Found

**Symptom**: `bash: uv: command not found`

**Solution**:
```bash
# Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or via pip as fallback
pip install uv

# Verify installation
uv --version
```

### Git Push Fails

**Symptom**: Permission denied or 403 error when pushing

**Common Causes**:
1. **Branch name mismatch**: Branch must start with `claude/` and end with session ID
2. **Network issues**: Temporary connection problems
3. **Authentication**: SSH key or token issues

**Solutions**:
```bash
# 1. Verify branch name format
git branch --show-current
# Should be: claude/setup-superclause-framework-{SESSION_ID}

# 2. Retry with exponential backoff (2s, 4s, 8s, 16s)
git push -u origin $(git branch --show-current)

# 3. Check authentication
git remote -v
ssh -T git@github.com  # For SSH
```

## 💡 Best Practices

### Development Workflow

1. **Start Every Session**:
   ```bash
   # Read documentation first
   cat PLANNING.md    # Architecture and principles
   cat TASK.md        # Current priorities
   cat KNOWLEDGE.md   # This file - insights and troubleshooting

   # Check git status
   git status
   git log --oneline -5
   ```

2. **Before Implementation**:
   - Read relevant documentation (official sources)
   - Check confidence level (≥90% to proceed)
   - Understand existing code patterns
   - Plan parallel vs sequential execution

3. **During Development**:
   - Run tests frequently: `uv run pytest`
   - Format as you go: `make format`
   - Commit small, logical changes
   - Update documentation alongside code

4. **Before Committing**:
   ```bash
   # Full validation
   make format      # Auto-format code
   make lint        # Check for issues
   make test        # Run test suite
   make verify      # Health check

   # Git workflow
   git status
   git add .
   git commit -m "feat: description"
   ```

### Plugin Development

1. **Editing Plugin Assets**:
   ```bash
   # ✅ CORRECT: Edit source
   vim plugins/superclaude/commands/agent.md

   # ❌ WRONG: Edit generated files
   vim dist/plugins/superclaude/commands/agent.md
   vim .claude-plugin/plugin.json
   ```

2. **After Editing Source**:
   ```bash
   # Rebuild plugin
   make build-plugin

   # Update project-local detection
   rm -rf .claude-plugin
   cp -r dist/plugins/superclaude/.claude-plugin .

   # (Optional) Sync to distribution repo
   make sync-plugin-repo
   ```

3. **Testing Plugin Changes**:
   - Restart Claude Code session to reload plugin
   - Test commands: `/pm`, `/research`, `/index-repo`
   - Verify hook execution (SessionStart)
   - Check skill availability

### Testing Strategies

1. **Test Organization**:
   ```
   tests/
   ├── unit/           → @pytest.mark.unit (auto-applied)
   │   ├── pm_agent/
   │   └── execution/
   └── integration/    → @pytest.mark.integration (auto-applied)
       └── workflows/
   ```

2. **Running Tests**:
   ```bash
   # All tests
   uv run pytest

   # Specific directory
   uv run pytest tests/pm_agent/ -v

   # By marker
   uv run pytest -m confidence_check
   uv run pytest -m "unit and not slow"

   # With coverage
   uv run pytest --cov=superclaude --cov-report=html
   ```

3. **Writing Tests**:
   ```python
   # Use provided fixtures
   @pytest.mark.confidence_check
   def test_feature(confidence_checker):
       context = {"has_official_docs": True}
       assert confidence_checker.assess(context) >= 0.9

   # Add complexity marker for token budgeting
   @pytest.mark.complexity("medium")  # simple, medium, complex
   def test_with_budget(token_budget):
       assert token_budget.limit == 1000
   ```

## 🎓 Learning & Resources

### Internal Documentation
- **README.md**: User-facing quick start
- **CLAUDE.md**: AI assistant development guide (auto-loaded)
- **PLANNING.md**: Architecture and design principles
- **TASK.md**: Current tasks and priorities
- **docs/**: Comprehensive documentation tree

### External Resources
- **Claude Code Docs**: https://docs.claude.ai/code
- **Pytest Plugin Development**: https://docs.pytest.org/en/stable/how-to/writing_plugins.html
- **UV Documentation**: https://github.com/astral-sh/uv
- **MCP Servers**: https://github.com/agiletec-inc/airis-mcp-gateway

### Community
- **GitHub Issues**: Report bugs and request features
- **GitHub Discussions**: Ask questions and share ideas
- **Contributing Guide**: See CONTRIBUTING.md for workflow

## 📝 Common Patterns

### Parallel Execution Pattern
```python
# Wave → Checkpoint → Wave
# Phase 1: Parallel reads
results = await asyncio.gather(
    read_file("file1.py"),
    read_file("file2.py"),
    read_file("file3.py"),
)

# Phase 2: Sequential analysis
analysis = analyze_results(results)

# Phase 3: Parallel edits
await asyncio.gather(
    edit_file("file1.py", changes1),
    edit_file("file2.py", changes2),
    edit_file("file3.py", changes3),
)
```

### Confidence Check Pattern
```python
# Before implementation
def should_proceed(task: str) -> bool:
    confidence = assess_confidence(
        has_official_docs=True,
        has_working_examples=True,
        understands_requirements=True,
        knows_architecture=True,
    )

    if confidence >= 0.9:
        return True
    elif confidence >= 0.7:
        present_alternatives()
        return False
    else:
        ask_clarifying_questions()
        return False
```

### Self-Check Pattern
```python
# After implementation
def validate_implementation(code: str, tests: list) -> tuple[bool, list]:
    issues = []

    # Evidence-based checks (no speculation)
    if not all(test.passed for test in tests):
        issues.append("Tests failing")

    if not has_documentation(code):
        issues.append("Missing documentation")

    if has_security_vulnerabilities(code):
        issues.append("Security issues detected")

    return (len(issues) == 0, issues)
```

## 🔄 Version History & Changes

### v4.1.6 (Current)
- Plugin build system with manifest templates
- Project-local detection with `.claude-plugin/`
- Documentation files: PLANNING.md, TASK.md, KNOWLEDGE.md
- Fixed asset paths to be project-root relative

### v4.0.x
- Migration from slash commands to TypeScript plugins
- Three core plugins: PM Agent, Research, Index
- MCP server integration framework

### v3.x and Earlier
- Original slash command system (deprecated)
- Monolithic command structure

---

**Remember**: This is a living document. Update it when you discover new insights, solve problems, or learn better approaches.

**Last Updated**: 2025-11-01
