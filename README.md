# Stock Picker 🤖📈

An AI-powered stock analysis and recommendation system that leverages the power of crewAI to provide intelligent investment insights. The system uses multiple specialized AI agents to research trending companies, analyze their potential, and recommend the best investment opportunities.

## ✨ Features

- **Multi-Agent AI System**: Collaborative AI agents working together for comprehensive analysis
- **Trending Company Detection**: Automatically identifies companies making news in specified sectors
- **Deep Financial Research**: Comprehensive analysis of market position, competitive landscape, and growth potential
- **Investment Recommendations**: AI-powered stock selection with detailed reasoning
- **Push Notifications**: Optional real-time notifications for investment decisions
- **Memory Persistence**: Long-term and short-term memory for consistent analysis across sessions
- **Configurable Sectors**: Analyze any sector of interest (Technology, Healthcare, Finance, etc.)

## 🚀 Quick Start

### Prerequisites

- Python 3.10, 3.11, or 3.12
- OpenAI API key
- UV package manager (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/stock_picker.git
   cd stock_picker
   ```

2. **Install dependencies using UV**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your API keys
   ```

4. **Run the stock picker**
   ```bash
   uv run stock-picker
   ```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - Push Notifications
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_app_token

# Optional - Customization
LOG_LEVEL=INFO
DEFAULT_SECTOR=Technology
MAX_COMPANIES=3
RESEARCH_DEPTH=comprehensive
```

### Command Line Options

```bash
# Analyze a specific sector
uv run stock-picker --sector Healthcare

# Limit the number of companies to research
uv run stock-picker --max-companies 5

# Set research depth
uv run stock-picker --research-depth expert

# Combine options
uv run stock-picker --sector Finance --max-companies 4 --research-depth comprehensive
```

## 🏗️ Architecture

### AI Agents

1. **Trending Company Finder**: Identifies companies making news in specified sectors
2. **Financial Researcher**: Conducts deep analysis of identified companies
3. **Stock Picker**: Evaluates research and selects the best investment opportunity
4. **Manager**: Orchestrates the workflow and delegates tasks

### Memory System

- **Long-term Memory**: Persistent storage across sessions using SQLite
- **Short-term Memory**: Context-aware memory using RAG (Retrieval-Augmented Generation)
- **Entity Memory**: Tracks key information about companies and sectors

### Data Flow

```
Input (Sector) → Trending Companies → Research Analysis → Investment Decision → Output
     ↓                ↓                    ↓                ↓              ↓
  Manager → Company Finder → Financial Researcher → Stock Picker → Decision Report
```

## 📁 Project Structure

```
stock_picker/
├── src/stock_picker/
│   ├── config/
│   │   ├── agents.yaml      # AI agent configurations
│   │   └── tasks.yaml       # Task definitions
│   ├── tools/
│   │   └── push_tool.py     # Push notification tool
│   ├── crew.py              # Main crew orchestration
│   └── main.py              # Entry point and CLI
├── output/                  # Generated reports and data
├── memory/                  # AI memory storage
├── pyproject.toml          # Project configuration
├── env.example             # Environment template
└── README.md               # This file
```

## 🛠️ Development

### Setting up Development Environment

1. **Install development dependencies**
   ```bash
   uv sync --group dev
   ```

2. **Run code formatting**
   ```bash
   uv run black src/
   uv run isort src/
   ```

3. **Run type checking**
   ```bash
   uv run mypy src/
   ```

### Adding New Tools

Create new tools in the `src/stock_picker/tools/` directory:

```python
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class MyToolInput(BaseModel):
    parameter: str = Field(description="Description of parameter")

class MyTool(BaseTool):
    name: str = "My Tool Name"
    description: str = "Description of what this tool does"
    args_schema: Type[BaseModel] = MyToolInput

    def _run(self, parameter: str) -> str:
        # Tool implementation
        return "Tool result"
```

### Adding New Agents

Update `src/stock_picker/config/agents.yaml`:

```yaml
new_agent:
  role: "Description of the agent's role"
  goal: "What the agent aims to achieve"
  backstory: "Agent's background and expertise"
  llm: "openai/gpt-4o-mini"
```

## 📊 Output Examples

### Trending Companies Report
```json
{
  "companies": [
    {
      "name": "Example Corp",
      "ticker": "EXMP",
      "reason": "Recent breakthrough in AI technology"
    }
  ]
}
```

### Investment Decision
```markdown
The chosen company for investment is Example Corp. Their innovative AI solutions 
and strong market position make them an excellent investment opportunity.

Companies not selected:
- Company B: Limited growth potential
- Company C: High regulatory risks
```

## 🔒 Security & Privacy

- API keys are stored in environment variables
- No sensitive data is logged
- Memory storage is local to your machine
- All external API calls use HTTPS

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add type hints to all functions
- Include docstrings for all public methods
- Write tests for new functionality
- Update documentation for API changes

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: [GitHub Wiki](https://github.com/yourusername/stock_picker/wiki)
- **Issues**: [GitHub Issues](https://github.com/yourusername/stock_picker/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/stock_picker/discussions)

## 🙏 Acknowledgments

- Built with [crewAI](https://crewai.com) - The AI Agent Framework
- Powered by OpenAI's GPT models
- Push notifications via [Pushover](https://pushover.net/)

## 📈 Roadmap

- [ ] Web dashboard for results visualization
- [ ] Historical performance tracking
- [ ] Integration with trading platforms
- [ ] Multi-language support
- [ ] Advanced risk assessment models
- [ ] Real-time market data integration

---

**Disclaimer**: This tool is for educational and research purposes only. Investment decisions should not be based solely on AI recommendations. Always conduct your own research and consult with financial advisors before making investment decisions.
