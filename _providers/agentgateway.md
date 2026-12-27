---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: AgentGateway Agentic Access
  operation_count: 9
  slug: agentgateway-agentic-access
  summary_line: 9 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: AgentGateway provides AI-native gateway capabilities for routing LLM traffic, federating MCP tools, enabling agent-to-agent communication, and applying security and observability controls across AI ag
  name: AgentGateway
  slug: agentgateway
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Config API from AgentGateway — 1 operation(s) for config.
  name: AgentGateway Config API
  phrasing_intents:
  - id: getConfigDump
    intent: Dump the runtime configuration
    question: How do I see the runtime configuration of my AgentGateway instance?
  phrasing_ops: 1
  slug: agentgateway-config-api
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Debug API from AgentGateway — 2 operation(s) for debug.
  name: AgentGateway Debug API
  phrasing_intents:
  - id: getDebugTrace
    intent: Stream a JSON trace of the next request
    question: How do I capture a JSON trace of the next request to AgentGateway?
  - id: getDebugTasks
    intent: Inspect the live tokio task tree
    question: Which tasks are running on the agent gateway right now?
  phrasing_ops: 2
  slug: agentgateway-debug-api
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Lifecycle API from AgentGateway — 1 operation(s) for lifecycle.
  name: AgentGateway Lifecycle API
  phrasing_intents:
  - id: postQuitquitquit
    intent: Shut down AgentGateway gracefully
    question: How do I shut down AgentGateway without restarting the process?
  phrasing_ops: 1
  slug: agentgateway-lifecycle-api
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Logging API from AgentGateway — 1 operation(s) for logging.
  name: AgentGateway Logging API
  phrasing_intents:
  - id: getLogging
    intent: Get the current logging level
    question: What logging level is AgentGateway running at right now?
  - id: postLogging
    intent: Change the logging level at runtime
    question: How do I turn up logging verbosity without restarting AgentGateway?
  phrasing_ops: 2
  slug: agentgateway-logging-api
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Memory API from AgentGateway — 1 operation(s) for memory.
  name: AgentGateway Memory API
  phrasing_intents:
  - id: getMemory
    intent: Get allocator and process memory stats
    question: How much memory is the agent allocator using right now?
  phrasing_ops: 1
  slug: agentgateway-memory-api
- baseURL: http://127.0.0.1:15000
  baseurl_source: declared
  description: The Profiling API from AgentGateway — 2 operation(s) for profiling.
  name: AgentGateway Profiling API
  phrasing_intents:
  - id: getDebugPprofProfile
    intent: Download a CPU profile for debugging
    question: How do I capture a CPU profile of AgentGateway for profiling?
  - id: getDebugPprofHeap
    intent: Download a heap profile for debugging
    question: How do I capture a heap profile to inspect memory usage?
  phrasing_ops: 2
  slug: agentgateway-profiling-api
artifact_total: 61
collections:
- collection_type: open
  name: AgentGateway Admin / Debug Config API
  slug: open-agentgateway-config-api
- collection_type: open
  name: AgentGateway Admin / Config Debug API
  slug: open-agentgateway-debug-api
- collection_type: open
  name: AgentGateway Admin / Debug Config Lifecycle API
  slug: open-agentgateway-lifecycle-api
- collection_type: open
  name: AgentGateway Admin / Debug Config Logging API
  slug: open-agentgateway-logging-api
- collection_type: open
  name: AgentGateway Admin / Debug Config Memory API
  slug: open-agentgateway-memory-api
- collection_type: open
  name: AgentGateway Admin / Debug Config Profiling API
  slug: open-agentgateway-profiling-api
- collection_type: open
  name: AgentGateway Admin / Debug API
  slug: open-agentgateway
common:
- group: company
  title: ''
  type: Website
  url: https://agentgateway.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://agentgateway.dev/docs/standalone/latest/reference/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lfprojects.org/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linuxfoundation.org/legal/privacy-policy
- group: other
  title: ''
  type: Charter
  url: https://github.com/agentgateway/agentgateway/blob/main/CHARTER.md
- group: docs
  title: Configuration Schema (LocalConfig) - first-party, JSON Schema draft 2020-12, 302 definitions
  type: JSONSchema
  url: https://agentgateway.dev/schema/config
- group: docs
  href: https://artifacts.apis.io/agentgateway/json-schema/agentgateway-config-schema.json
  title: Configuration Schema (LocalConfig) - verbatim capture of https://agentgateway.dev/schema/config
  type: JSONSchema
  url: json-schema/agentgateway-config-schema.json
- group: design
  href: https://artifacts.apis.io/agentgateway/json-structure/agentgateway-route-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/agentgateway-route-structure.json
- group: build
  title: ''
  type: Examples
  url: https://github.com/agentgateway/agentgateway/tree/main/examples
- group: design
  href: https://artifacts.apis.io/agentgateway/rules/agentgateway-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agentgateway-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/agentgateway/plans/agentgateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentgateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentgateway/rate-limits/agentgateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentgateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentgateway/finops/agentgateway-finops.yml
  title: ''
  type: FinOps
  url: finops/agentgateway-finops.yml
- group: build
  href: https://artifacts.apis.io/agentgateway/packages/agentgateway-packages.yml
  title: ''
  type: Packages
  url: packages/agentgateway-packages.yml
- group: build
  href: https://artifacts.apis.io/agentgateway/cli/agentgateway-cli.yml
  title: ''
  type: CLI
  url: cli/agentgateway-cli.yml
- group: auth
  href: https://artifacts.apis.io/agentgateway/authentication/agentgateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentgateway-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/conventions/agentgateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentgateway-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/conformance/agentgateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentgateway-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/errors/agentgateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentgateway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/lifecycle/agentgateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentgateway-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://agentgateway.dev/docs/standalone/latest/reference/release-notes/
- group: operate
  href: https://artifacts.apis.io/agentgateway/changelog/agentgateway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentgateway-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/data-model/agentgateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentgateway-data-model.yml
- group: start
  href: https://artifacts.apis.io/agentgateway/sandbox/agentgateway-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentgateway-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agentgateway/webhooks/agentgateway-webhooks.yml
  title: ''
  type: Webhooks
  url: webhooks/agentgateway-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/agentgateway/agentgateway/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/agentgateway/security/agentgateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentgateway-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agentgateway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/agentgateway/llms/agentgateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentgateway-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentgateway/well-known/agentgateway-well-known.yml
  title: ''
  type: WellKnown-probe
  url: well-known/agentgateway-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agentgateway/mcp/agentgateway-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/agentgateway-mcp.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/agentgateway/agentgateway/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/agentgateway/agentgateway/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/agentgateway/agentgateway/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/agentgateway/agentgateway/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/agentgateway/agentgateway/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/agentgateway/agentic-access/agentgateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentgateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentgateway/security/agentgateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentgateway-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentgateway
- group: docs
  title: LLM Backend Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agentgateway/refs/heads/main/json-schema/agentgateway-llm-backend-schema.json
- group: docs
  title: MCP Target Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agentgateway/refs/heads/main/json-schema/agentgateway-mcp-target-schema.json
- group: docs
  title: Route Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agentgateway/refs/heads/main/json-schema/agentgateway-route-schema.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/agentgateway/refs/heads/main/json-ld/agentgateway-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/agentgateway/refs/heads/main/vocabulary/agentgateway-vocabulary.yaml
- group: start
  title: ''
  type: Portal
  url: https://agentgateway.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://agentgateway.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://agentgateway.dev/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/y9efgEmppm
- group: agent
  title: ''
  type: LlmsText
  url: https://agentgateway.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://agentgateway.dev/blog/index.xml
- group: commercial
  href: https://artifacts.apis.io/agentgateway/terms/agentgateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentgateway-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/agentgateway/data-license/agentgateway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentgateway-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentgateway/website
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentgateway.dev/.well-known/agent-skills/index.json
created: '2026-03-27'
description: AgentGateway is an open-source, AI-native proxy and gateway for routing, observing, and governing traffic to and from AI agents, LLM providers, and MCP servers. Built on the A2A and MCP protocols, it provides a unified gateway for LLM consumption, MCP tool federation, agent-to-agent communication, security, and observability. AgentGateway supports multi-provider LLM routing across OpenAI, Anthropic, Google Gemini, AWS Bedrock, and Azure OpenAI with built-in RBAC, JWT authentication, rate limiting, and OpenTelemetry integration.
examples:
- key_count: 8
  name: AgentGateway Llm Backend Example
  slug: agentgateway-llm-backend-example
- key_count: 6
  name: AgentGateway Mcp Target Example
  slug: agentgateway-mcp-target-example
- key_count: 5
  name: AgentGateway Route Example
  slug: agentgateway-route-example
features:
- description: Routes traffic to OpenAI, Anthropic, Google Gemini, AWS Bedrock, and Azure OpenAI through a unified API with model aliasing, failover, and load balancing.
  name: LLM Gateway
- description: Connects LLMs to tools via Model Context Protocol with static and dynamic routing, tool federation, and stateful MCP sessions.
  name: MCP Gateway
- description: Enables secure, governed communication between AI agents using the A2A protocol for multi-agent orchestration.
  name: Agent-to-Agent (A2A) Gateway
- description: Intelligently routes requests to self-hosted models based on GPU utilization and request priority.
  name: Inference Routing
- description: Provides JWT, OAuth2, API key management, CORS, CSRF protection, MCP authentication, and external authorization support.
  name: Security and Authentication
- description: Supports request routing and matching, header manipulation, rate limiting, retries, gRPC routing, traffic splitting, and direct responses.
  name: Traffic Management
- description: Integrates with OpenTelemetry for metrics, traces, and access logging with a built-in Admin UI and debugging tools.
  name: Observability
- description: Applies prompt guards, content filtering, regex filters, moderation policies, and custom webhooks for AI safety.
  name: Guardrails
- description: Tracks budget and spend limits per user, team, or application with RBAC-based controls on LLM consumption.
  name: Cost Controls
- description: Supports prompt templates and enrichment for standardizing and augmenting requests before routing to LLM providers.
  name: Prompt Enrichment
finops:
- has_sources: true
  method: derived
  name: AgentGateway Finops
  primary_unit: ''
  service_category: ''
  slug: agentgateway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agentgateway.png
integrations:
- description: Route to OpenAI GPT models through the AgentGateway LLM backend with model aliasing and budget controls.
  name: OpenAI
- description: Connect to Anthropic Claude models via the unified LLM gateway with failover and load balancing.
  name: Anthropic
- description: Route traffic to Google Gemini models through the AgentGateway multi-provider backend.
  name: Google Gemini
- description: Integrate with AWS Bedrock for managed LLM access via the AgentGateway routing layer.
  name: AWS Bedrock
- description: Route requests to Azure-hosted OpenAI models through the unified gateway API.
  name: Azure OpenAI
- description: Connect to locally hosted Ollama models for self-hosted inference routing.
  name: Ollama
- description: Route to vLLM inference servers with GPU utilization-aware routing for optimal performance.
  name: vLLM
- description: Export metrics, traces, and logs to any OpenTelemetry-compatible observability backend.
  name: OpenTelemetry
- description: Deploy and configure AgentGateway on Kubernetes using the standard Gateway API for dynamic configuration.
  name: Kubernetes Gateway API
json_schemas:
- name: LocalConfig
  property_count: 14
  slug: agentgateway-config
- name: LLMBackend
  property_count: 8
  slug: agentgateway-llm-backend
- name: MCPTarget
  property_count: 6
  slug: agentgateway-mcp-target
- name: Route
  property_count: 5
  slug: agentgateway-route
json_structures:
- name: AgentGateway Llm Backend Structure
  property_count: 8
  slug: agentgateway-llm-backend-structure
- name: AgentGateway Mcp Target Structure
  property_count: 6
  slug: agentgateway-mcp-target-structure
- name: AgentGateway Route Structure
  property_count: 5
  slug: agentgateway-route-structure
jsonld:
- class_count: 5
  name: Agentgateway Context
  property_count: 21
  slug: agentgateway-context
layout: provider
modified: '2026-08-30'
name: AgentGateway
nav: Providers
network: true
overview: 'AgentGateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Config API, Debug API, Lifecycle API, and 4 more. Tagged areas include AI Gateway, API Gateway, MCP, LLM, and A2A.


  The AgentGateway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentGateway''s developer surface includes API reference, code examples, CLI, authentication, changelog, sandbox, developer portal, and 47 more developer resources.'
plans:
- name: AgentGateway Plans Pricing
  plan_count: 0
  slug: agentgateway-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AgentGateway Rate Limits
  slug: agentgateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AgentGateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: agentgateway-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: base
      contribution: 2.91
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.83
  coverage:
    artifact_dirs: 41
    catalog_earned: 51.7
    catalog_earned_first_party: 0.0
    catalog_gap: 63.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 28.0
    contract_quality: 53.6
    developer_ergonomics: 62.2
    discoverability: 64.3
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 75.0
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentgateway/agentgateway-2026-06-20T170015.png
security:
- kind: authentication
  name: AgentGateway Authentication
  slug: agentgateway-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgentGateway Domain Security
  slug: agentgateway-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: AgentGateway Vulnerability Disclosure
  slug: agentgateway-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: agentgateway-change-log-level
  slug: agentgateway-change-log-level
  url: https://artifacts.apis.io/agentgateway/skills/agentgateway-change-log-level.md
- name: agentgateway-inspect-running-config
  slug: agentgateway-inspect-running-config
  url: https://artifacts.apis.io/agentgateway/skills/agentgateway-inspect-running-config.md
- name: agentgateway-trace-and-profile
  slug: agentgateway-trace-and-profile
  url: https://artifacts.apis.io/agentgateway/skills/agentgateway-trace-and-profile.md
slug: agentgateway
tags:
- AI Gateway
- API Gateway
- MCP
- LLM
- A2A
- Open Source
- CNCF
- Observability
- Security
use_cases:
- description: Route requests across multiple LLM providers with a single API, enabling failover, load balancing, and cost optimization without changing client code.
  name: Unified LLM Routing
- description: Aggregate tools from multiple MCP servers behind a single gateway endpoint, enabling agents to discover and invoke tools from any connected MCP server.
  name: MCP Tool Federation
- description: Apply organization-wide security policies, rate limits, budget controls, and content filters to all AI agent traffic through a centralized gateway.
  name: Enterprise AI Governance
- description: Convert existing REST APIs into MCP-native tool endpoints that AI agents can discover and invoke through the Model Context Protocol.
  name: REST API to MCP Conversion
- description: Enable secure agent-to-agent communication using the A2A protocol, allowing specialized agents to delegate tasks to each other through the gateway.
  name: Multi-Agent Orchestration
- description: Collect unified telemetry across all AI agent and LLM interactions to monitor cost, latency, and behavior at scale.
  name: Observability and Debugging
website: https://agentgateway.dev/
---
