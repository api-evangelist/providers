---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/flow-ai/plans/flow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flow-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://flow-ai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flow-ai.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://flow-ai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flow-ai.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://flow-ai.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://flow-ai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flow-ai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowaicom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flow-ai.com/legal
- group: operate
  title: ''
  type: Support
  url: mailto:hello@flow-ai.com
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/flowaicom
- group: company
  title: ''
  type: Twitter
  url: https://x.com/flowaicom
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@flowaicom
- group: agent
  href: https://artifacts.apis.io/flow-ai/llms/flow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flow-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/flow-ai/packages/flow-ai-packages.yml
  title: ''
  type: Packages
  url: packages/flow-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/flow-ai/packages/flow-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/flow-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/flow-ai/mcp/flow-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flow-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flow-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/flow-ai/changelog/flow-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flow-ai-changelog.yml
- group: build
  href: https://artifacts.apis.io/flow-ai/cli/flow-ai-cli.yml
  title: ''
  type: CLI
  url: cli/flow-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/flow-ai/authentication/flow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flow-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/flow-ai/conventions/flow-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flow-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/flow-ai/sandbox/flow-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flow-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/flow-ai/conformance/flow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flow-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flow-ai.com/legal
- group: auth
  href: https://artifacts.apis.io/flow-ai/security/flow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/flow-ai/privacy/flow-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flow-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flow-ai/compliance/flow-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flow-ai-compliance.yml
created: '2026-07-17'
description: Flow AI builds infrastructure for embedding schema-aware, deterministic AI agents directly inside analytical SaaS products. Its flagship flowai-harness is a Rust-native runtime with a Python SDK for building production-grade data agents on top of your own data product, organized around five primitives - a data catalog agents use to resolve intent, typed plans and actions executed as auditable state machines with human approval gates, an embedded runtime, Studio (a local UI to run, debug, and evaluate agents), and self-improvement. It runs inside your infrastructure with your own model keys (OpenAI, Anthropic, Gemini, Llama, Mistral, Qwen) and warehouse (Postgres, Snowflake, BigQuery, Databricks, DuckDB). The team also publishes the open Flow Judge LLM-as-a-judge evaluation model and the flow-eval evaluation engine.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flow-ai.png
layout: provider
mcp_servers:
- description: flowai-harness can expose its runtime tools as Model Context Protocol (MCP) servers, so an MCP-aware client (Claude, IDEs, agents) can call the data-agent tools defined in a Flow AI runtime. This is a
  name: Flow AI MCP Server
  slug: flowai-harness
modified: '2026-07-19'
name: Flow AI
nav: Providers
network: true
overview: 'Flow AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Infrastructure, and LLM Evaluation.


  Flow AI''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, YouTube channel, and 22 more developer resources.'
plans:
- name: Flow AI Plans Pricing
  plan_count: 2
  slug: flow-ai-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 36.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 80.8
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 36.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow-ai/flow-ai-2026-07-25T214827.png
security:
- kind: authentication
  name: Flow AI Authentication
  slug: flow-ai-authentication
  summary_line: provider-api-key/sso · 2 schemes
- kind: domain-security
  name: Flow AI Domain Security
  slug: flow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Build a coordinator-planner-executor data agent
  slug: flow-ai-build-data-agent
  url: https://artifacts.apis.io/flow-ai/skills/flow-ai-build-data-agent.md
slug: flow-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Infrastructure
- LLM Evaluation
- Data
- Runtime
- SDK
- MCP
- Analytics
website: https://flow-ai.com
---
