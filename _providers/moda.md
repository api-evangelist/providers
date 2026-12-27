---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP ingestion API for sending LLM/agent conversation events to Moda. Accepts batched events (conversation_id, role, message, plus token/model/trace metadata) over a single POST endpoint, authenticate
  name: Moda Ingestion API
  slug: moda-ingestion-api
- description: 'Read-only analytics API for programmatic access to Moda conversation data: overview/KPIs, conversations, world state, topic clusters, frustrations, and tool failures. Authenticated with an API key via'
  name: Moda Data API
  slug: moda-data-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/moda/security/moda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moda.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moda.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moda.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.moda.dev/ingestion/direct-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moda.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://moda.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://moda.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://moda.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moda.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moda.dev/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://moda.dev/login
- group: operate
  title: ''
  type: Support
  url: https://moda.dev/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ModaLabs
- group: build
  href: https://artifacts.apis.io/moda/packages/moda-packages.yml
  title: ''
  type: Packages
  url: packages/moda-packages.yml
- group: build
  href: https://artifacts.apis.io/moda/packages/moda-packages.yml
  title: ''
  type: SDKs
  url: packages/moda-packages.yml
- group: build
  href: https://artifacts.apis.io/moda/cli/moda-cli.yml
  title: ''
  type: CLI
  url: cli/moda-cli.yml
- group: agent
  href: https://artifacts.apis.io/moda/mcp/moda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moda-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/moda/llms/moda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moda-llms.txt
- group: auth
  href: https://artifacts.apis.io/moda/authentication/moda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moda-authentication.yml
- group: design
  href: https://artifacts.apis.io/moda/conventions/moda-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moda-conventions.yml
- group: design
  href: https://artifacts.apis.io/moda/errors/moda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moda/lifecycle/moda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moda-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moda/conformance/moda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moda-conformance.yml
- group: design
  href: https://artifacts.apis.io/moda/data-model/moda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moda-data-model.yml
- group: operate
  href: https://artifacts.apis.io/moda/changelog/moda-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moda-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/moda/terms/moda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moda/privacy/moda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moda/eligibility/moda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moda/data-license/moda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moda-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://moda.dev/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Moda is a continual-learning and observability layer for AI agents and LLM-native software, built by ModaLabs (YC W26, San Francisco). It turns production agent traces into validated improvements to the agent harness (prompts, tools, workflows, retrieval, memory, evals) rather than the model weights. The platform ingests conversations via a lightweight SDK plus OpenTelemetry/OTLP intake, then provides intent discovery, behavioral failure detection, tool-call failure taxonomies, frustration root-cause attribution, and prompt management. Moda exposes an HTTP ingestion API, a read-only Data API for analytics, first-party Python and TypeScript SDKs, a CLI, a production MCP server, and Claude Code skills so teams and agents can query and act on their agent analytics.
image: https://avatars.githubusercontent.com/u/242691421?v=4
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP requiring an API key; 9 tools listed.
  name: Moda MCP Server
  slug: moda
modified: '2026-07-20'
name: Moda
nav: Providers
network: true
overview: 'Moda is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, LLM Observability, Agent Analytics, and Continual Learning.


  Moda''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, pricing, support, and 25 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 63.3
    operational_transparency: 19.0
  previous_composite: 37.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moda/moda-2026-08-07T183912.png
security:
- kind: authentication
  name: Moda Authentication
  slug: moda-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Moda Domain Security
  slug: moda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: moda-instrument-and-ingest
  slug: moda-instrument-and-ingest
  url: https://artifacts.apis.io/moda/skills/moda-instrument-and-ingest.md
- name: moda-setup
  slug: moda-setup
  url: https://artifacts.apis.io/moda/skills/moda-setup.md
slug: moda
tags:
- Company
- AI Agents
- LLM Observability
- Agent Analytics
- Continual Learning
- Monitoring
- Developer Tools
- MCP
- OpenTelemetry
- Prompt Management
- Y Combinator
website: https://moda.dev
---
