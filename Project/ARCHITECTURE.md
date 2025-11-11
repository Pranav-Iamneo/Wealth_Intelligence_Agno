# Wealth Intelligence System - Architecture Documentation

## System Overview

The Wealth Intelligence System is a sophisticated AI-powered platform designed to provide comprehensive wealth management services to ultra-high-net-worth individuals and families. The system employs a multi-agent architecture powered by Google Gemini 2.0 Flash through the Agno framework.

---

## Architecture Layers

### 1. Presentation Layer

The presentation layer provides three distinct interfaces for different use cases:

#### Streamlit Web UI
- **Purpose**: Primary user interface for wealth advisors and clients
- **Features**:
  - Interactive dashboard with real-time visualizations
  - 8 specialized pages covering all wealth management aspects
  - Client selection and profile management
  - Recommendation review and approval workflows
  - Feedback submission and tracking
- **Technology**: Streamlit with Plotly visualizations

#### FastAPI REST API
- **Purpose**: Programmatic access for system integrations
- **Features**:
  - RESTful endpoints for all core functions
  - JSON request/response format
  - Async operation support
  - OpenAPI/Swagger documentation
- **Technology**: FastAPI with Uvicorn server

#### Command Line Interface (CLI)
- **Purpose**: Terminal-based access for scripts and automation
- **Features**:
  - Menu-driven navigation
  - Batch processing capability
  - Script integration support
  - Lightweight operation
- **Technology**: Python argparse

---

### 2. Business Logic Layer

#### WealthOrchestrator
The central coordinator for all AI agent interactions.

**Responsibilities**:
- Route requests to appropriate specialized agents
- Coordinate multi-agent workflows
- Format data for agent consumption
- Aggregate results from multiple agents
- Manage execution flow

**Key Methods**:
- `assess_wealth()` - Route to Wealth Assessment Agent
- `develop_wealth_strategy()` - Route to Strategy Agent
- `analyze_preservation_needs()` - Route to Preservation Agent
- `create_legacy_plan()` - Route to Legacy Planning Agent
- `comprehensive_wealth_review()` - Execute all agents sequentially

**Design Pattern**: Orchestrator/Coordinator Pattern

#### ApprovalManager
Manages human-in-the-loop approval workflows for critical recommendations.

**Responsibilities**:
- Submit recommendations for advisor review
- Track approval status and history
- Handle approve/reject/revision workflows
- Query pending approvals by priority
- Maintain audit trail

**Key Methods**:
- `submit_for_approval()` - Submit recommendation
- `approve_recommendation()` - Approve pending item
- `reject_recommendation()` - Reject with reason
- `request_revision()` - Request changes
- `get_pending_approvals()` - Query pending items

**Design Pattern**: Workflow/State Management Pattern

#### FeedbackHandler
Collects and processes client feedback for continuous improvement.

**Responsibilities**:
- Collect client feedback on recommendations
- Track implementation outcomes
- Rate recommendation quality
- Manage clarification requests
- Generate feedback analytics

**Key Methods**:
- `submit_feedback()` - Submit client feedback
- `rate_recommendation()` - Rate 1-5 stars
- `mark_recommendation_implemented()` - Track outcomes
- `get_implementation_statistics()` - Analytics
- `get_pending_clarifications()` - Query open questions

**Design Pattern**: Feedback Loop Pattern

---

### 3. AI Agent Layer

Four specialized AI agents, each powered by Google Gemini 2.0 Flash through Agno.

#### Wealth Assessment Agent

**Domain**: Portfolio analysis and benchmarking

**Capabilities**:
- Total wealth evaluation across all asset classes
- Asset concentration and diversification analysis
- Performance benchmarking vs. indices
- Risk-adjusted return calculations (Sharpe ratio, etc.)
- Liquidity profile assessment

**Instructions**: Configured as elite wealth assessment specialist with expertise in:
- Liquid and illiquid asset analysis
- Real estate and business valuation
- Alternative investment assessment
- Correlation analysis
- Peer benchmarking

#### Wealth Strategy Agent

**Domain**: Growth optimization and strategic planning

**Capabilities**:
- Customized wealth accumulation strategies
- Asset allocation optimization
- Tax-efficient structuring
- Alternative investment recommendations
- Liquidity management planning

**Instructions**: Configured as premier wealth strategy architect with expertise in:
- Multi-generational wealth building
- Public and private market allocation
- Tax optimization structures
- Credit facility strategies
- Risk mitigation approaches

#### Wealth Preservation Agent

**Domain**: Risk management and asset protection

**Capabilities**:
- Asset protection structure analysis
- Comprehensive risk assessment
- Insurance coverage review
- Business succession risk evaluation
- Hedging and downside protection strategies

**Instructions**: Configured as elite preservation specialist with expertise in:
- Asset protection trusts and entities
- Multi-faceted risk analysis
- Specialty insurance strategies
- Key person risk mitigation
- Crisis protection planning

#### Legacy Planning Agent

**Domain**: Estate planning and wealth transfer

**Capabilities**:
- Estate planning structure design
- Wealth transfer tax minimization
- Business succession planning
- Philanthropic strategy development
- Family governance frameworks

**Instructions**: Configured as distinguished legacy architect with expertise in:
- Trust structures (GRAT, QPRT, Dynasty, etc.)
- Generation-skipping strategies
- Charitable giving vehicles
- Digital asset succession
- Multi-generational planning

---

### 4. Utility Layer

#### Database Module (`utils/database.py`)

**Purpose**: Centralized database operations and management

**Functions**:
- `get_db_connection()` - Connection with row factory
- `close_db_connection()` - Safe connection closure
- `initialize_wealth_database()` - Schema creation
- `execute_query()` - SELECT operations
- `execute_insert()` - INSERT operations
- `execute_update()` - UPDATE/DELETE operations

**Database Schema**: 9 core tables plus 3 dynamic tables
- Clients, holdings, portfolios, goals, transactions
- Risk assessments, estate plans, advisors, relationships
- Approval requests, feedback, implementation tracking

#### Logger Module (`utils/logger.py`)

**Purpose**: Structured logging configuration

**Features**:
- JSON formatting for production
- Simple formatting for debug
- Configurable log levels
- Console output handler
- Per-module logger instances

**Usage**:
```python
from utils.logger import setup_logger
logger = setup_logger(__name__)
logger.info("Message")
```

#### Validators Module (`utils/validators.py`)

**Purpose**: Input validation and data integrity

**Validators**:
- `validate_email()` - Email format validation
- `validate_client_data()` - Client profile validation
- `validate_wealth_data()` - Holdings validation
- `validate_investment_data()` - Portfolio validation
- `validate_numeric()` - Numeric range validation
- `validate_date()` - Date format validation

**Returns**: Tuple of `(is_valid: bool, error_message: str)`

---

### 5. Data Layer

#### SQLite Database

**Choice Rationale**:
- Serverless, zero-configuration
- ACID compliance
- Suitable for small to medium deployments
- Easy backup and portability
- Can migrate to PostgreSQL for scale

**Schema Design**:

**Core Tables (9)**:
1. `clients` - Client profiles and metadata
2. `wealth_holdings` - Comprehensive asset tracking
3. `investment_portfolios` - Traditional investments
4. `wealth_goals` - Wealth objectives
5. `wealth_transactions` - Financial movements
6. `risk_assessments` - Risk analysis results
7. `estate_plans` - Estate planning details
8. `wealth_advisors` - Professional advisors
9. `client_advisors` - Client-advisor relationships

**Dynamic Tables (3)** - Created on first use:
10. `approval_requests` - Approval workflow tracking
11. `client_feedback` - Feedback collection
12. `recommendation_implementation` - Outcome tracking

---

## Design Patterns

### 1. Multi-Agent Pattern
- **Purpose**: Specialized expertise domains
- **Implementation**: 4 agents with distinct responsibilities
- **Coordination**: Central orchestrator manages workflows
- **Benefits**:
  - Clear separation of concerns
  - Specialized prompt engineering per domain
  - Parallel processing capability
  - Independent scaling of agents

### 2. Orchestrator Pattern
- **Purpose**: Coordinate multiple agents
- **Implementation**: `WealthOrchestrator` class
- **Benefits**:
  - Single point of interaction
  - Workflow management
  - Result aggregation
  - Error handling centralization

### 3. Workflow/State Management
- **Purpose**: Track approval lifecycle
- **Implementation**: `ApprovalManager` with status tracking
- **States**: pending → approved/rejected/revision_requested
- **Benefits**:
  - Clear audit trail
  - Human oversight
  - Compliance support
  - Process transparency

### 4. Feedback Loop Pattern
- **Purpose**: Continuous improvement
- **Implementation**: `FeedbackHandler` with ratings and outcomes
- **Benefits**:
  - Quality measurement
  - Implementation tracking
  - Client satisfaction monitoring
  - System refinement

### 5. Repository Pattern
- **Purpose**: Data access abstraction
- **Implementation**: Database utility functions
- **Benefits**:
  - Consistent data access
  - SQL injection prevention
  - Easy database switching
  - Centralized connection management

---

## Data Flow

### Typical Wealth Assessment Flow

```
1. User Request (via UI/API/CLI)
   ↓
2. Main Application (main.py)
   - Parse request
   - Load client data
   ↓
3. WealthOrchestrator
   - Receive client data
   - Format for agent
   ↓
4. Wealth Assessment Agent (Gemini 2.0)
   - Analyze portfolio
   - Calculate metrics
   - Generate insights
   ↓
5. WealthOrchestrator
   - Receive agent response
   - Format for presentation
   ↓
6. Main Application
   - Display results
   - Offer save/approve options
   ↓
7. (Optional) ApprovalManager
   - Submit for advisor review
   - Track approval status
   ↓
8. (Optional) FeedbackHandler
   - Collect client feedback
   - Track implementation
```

### Comprehensive Review Flow

```
1. User initiates comprehensive review
   ↓
2. WealthOrchestrator.comprehensive_wealth_review()
   ↓
3. Sequential Agent Execution:
   a. Wealth Assessment Agent
      ↓
   b. Wealth Strategy Agent
      ↓
   c. Wealth Preservation Agent
      ↓
   d. Legacy Planning Agent
   ↓
4. Result Aggregation
   ↓
5. Presentation (tabbed or sectioned)
```

---

## Security Architecture

### Authentication & Authorization
- **Current**: Environment-based API key
- **Future**: OAuth 2.0, Role-based access control (RBAC)

### Data Protection
- **In Transit**: HTTPS (when deployed)
- **At Rest**: File system permissions on SQLite
- **Secrets**: Environment variables, not in code

### Input Validation
- All user inputs validated before processing
- SQL injection prevention via parameterized queries
- Email format validation
- Numeric range validation
- Required field enforcement

### Audit Trail
- All approvals tracked with timestamps
- Feedback history maintained
- Implementation outcomes recorded
- Database triggers for sensitive operations (future)

---

## Scalability Considerations

### Current Limitations
- Single SQLite database (file-based)
- Sequential agent execution
- Single server deployment

### Scaling Strategies

**Horizontal Scaling**:
- Move to PostgreSQL/MySQL for multi-user
- Deploy multiple API server instances
- Load balancer for traffic distribution
- Redis for session management

**Vertical Scaling**:
- Increase server resources
- Optimize database queries
- Implement caching layer
- Batch processing for heavy operations

**Agent Scaling**:
- Parallel agent execution
- Agent result caching
- Rate limiting and throttling
- Agent pool management

---

## Performance Optimization

### Database Optimization
- Indexes on frequently queried columns
- Query result pagination
- Connection pooling
- Prepared statements

### Agent Optimization
- Prompt caching for repeated queries
- Result memoization
- Batch request handling
- Async agent execution

### UI Optimization
- Lazy loading of data
- Progressive rendering
- Client-side caching
- Optimistic updates

---

## Error Handling Strategy

### Layers of Error Handling

**1. Input Validation Layer**
- Catch invalid inputs before processing
- Return user-friendly error messages
- Log validation failures

**2. Database Layer**
- Handle connection failures
- Transaction rollback on errors
- Constraint violation handling
- Log database errors

**3. Agent Layer**
- API timeout handling
- Rate limit retry logic
- Fallback responses
- Log agent errors

**4. Presentation Layer**
- User-friendly error displays
- Graceful degradation
- Error recovery options
- Support contact information

---

## Monitoring & Observability

### Logging Strategy
- **DEBUG**: Development and troubleshooting
- **INFO**: Normal operations and milestones
- **WARNING**: Unexpected but handled situations
- **ERROR**: Failures requiring attention

### Metrics to Track
- Agent response times
- Database query performance
- API endpoint latency
- User session duration
- Approval workflow times
- Feedback submission rates

### Future Monitoring
- Application Performance Monitoring (APM)
- Real-time dashboards
- Alerting on errors/anomalies
- Usage analytics
- Cost tracking (API calls)

---

## Deployment Architecture

### Current: Single Server
```
┌─────────────────────────────┐
│   Single Server             │
│  ┌──────────────────────┐   │
│  │  Streamlit UI        │   │
│  │  FastAPI Server      │   │
│  │  AI Agents           │   │
│  │  SQLite Database     │   │
│  └──────────────────────┘   │
└─────────────────────────────┘
```

### Future: Distributed
```
┌──────────┐    ┌──────────┐    ┌──────────┐
│  Web UI  │───▶│   Load   │◀───│   API    │
│ (Static) │    │ Balancer │    │ Clients  │
└──────────┘    └────┬─────┘    └──────────┘
                     │
         ┌───────────┼───────────┐
         ▼           ▼           ▼
    ┌────────┐  ┌────────┐  ┌────────┐
    │ API    │  │ API    │  │ API    │
    │Server 1│  │Server 2│  │Server 3│
    └────┬───┘  └────┬───┘  └────┬───┘
         └───────────┼───────────┘
                     ▼
              ┌────────────┐
              │ PostgreSQL │
              │  Database  │
              └────────────┘
```

---

## Technology Decisions

### Why Gemini 2.0 Flash?
- State-of-the-art performance
- Fast inference times
- Multimodal capabilities
- Cost-effective
- Strong reasoning for financial analysis

### Why Agno Framework?
- Multi-agent orchestration built-in
- Clean agent abstraction
- Easy model switching
- Debug mode support
- Production-ready

### Why Streamlit?
- Rapid UI development
- Python-native (no frontend skills needed)
- Rich visualization support
- Easy deployment
- Active community

### Why FastAPI?
- Modern async support
- Automatic OpenAPI docs
- Fast performance
- Type safety with Pydantic
- Easy testing

### Why SQLite?
- Zero configuration
- Serverless architecture
- ACID compliance
- Easy backup/restore
- Migration path to SQL databases

---

## Future Architecture Enhancements

### Microservices Architecture
- Separate agent services
- API gateway pattern
- Service mesh for communication
- Container orchestration (Kubernetes)

### Event-Driven Architecture
- Message queue (RabbitMQ/Kafka)
- Asynchronous processing
- Event sourcing for audit
- CQRS pattern implementation

### Caching Layer
- Redis for session data
- Agent response caching
- Database query caching
- CDN for static assets

### Advanced AI Features
- Fine-tuned models for specific tasks
- Ensemble model predictions
- Reinforcement learning from feedback
- Automated prompt optimization

---

**Document Version**: 1.0
**Last Updated**: 2025
**Maintained By**: Wealth Intelligence Team
