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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.uselemma.ai
  baseurl_source: declared
  description: The Artifacts API from Lemma — 6 operation(s) for artifacts.
  name: Lemma Artifacts API
  slug: uselemma-artifacts-api
- baseURL: https://api.uselemma.ai
  baseurl_source: declared
  description: The Issues API from Lemma — 8 operation(s) for issues.
  name: Lemma Issues API
  slug: uselemma-issues-api
- baseURL: https://api.uselemma.ai
  baseurl_source: declared
  description: The Projects API from Lemma — 6 operation(s) for projects.
  name: Lemma Projects API
  slug: uselemma-projects-api
- baseURL: https://api.uselemma.ai
  baseurl_source: declared
  description: The Traces API from Lemma — 17 operation(s) for traces.
  name: Lemma Traces API
  slug: uselemma-traces-api
artifact_total: 17
asyncapis:
- description: ''
  name: Uselemma Webhooks
  slug: uselemma-webhooks
collections:
- collection_type: open
  name: Lemma Platform Artifacts API
  slug: open-uselemma-artifacts-api
- collection_type: open
  name: Lemma Platform Artifacts Issues API
  slug: open-uselemma-issues-api
- collection_type: open
  name: Lemma Platform Artifacts Projects API
  slug: open-uselemma-projects-api
- collection_type: open
  name: Lemma Platform Artifacts Traces API
  slug: open-uselemma-traces-api
common:
- group: auth
  href: https://artifacts.apis.io/uselemma/security/uselemma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uselemma-domain-security.yml
- group: other
  href: https://artifacts.apis.io/uselemma/capabilities/uselemma-capability-edges.yml
  title: Lemma Business Capability Map
  type: CapabilityMap
  url: capabilities/uselemma-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/uselemma/overlays/uselemma-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uselemma-platform-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.uselemma.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uselemma.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uselemma.ai/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.uselemma.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.uselemma.ai/changelog
- group: operate
  href: https://artifacts.apis.io/uselemma/changelog/uselemma-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uselemma-changelog.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uselemma
- group: start
  title: ''
  type: Login
  url: https://platform.uselemma.ai
- group: operate
  title: ''
  type: Support
  url: https://github.com/uselemma/lemma/issues
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.uselemma.ai/
- group: auth
  href: https://artifacts.apis.io/uselemma/security/uselemma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uselemma-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/uselemma/mcp/uselemma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uselemma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uselemma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/uselemma/llms/uselemma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uselemma-llms.txt
- group: build
  href: https://artifacts.apis.io/uselemma/packages/uselemma-packages.yml
  title: ''
  type: Packages
  url: packages/uselemma-packages.yml
- group: build
  href: https://artifacts.apis.io/uselemma/packages/uselemma-packages.yml
  title: ''
  type: SDKs
  url: packages/uselemma-packages.yml
- group: design
  href: https://artifacts.apis.io/uselemma/asyncapi/uselemma-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uselemma-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uselemma/conventions/uselemma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uselemma-conventions.yml
- group: design
  href: https://artifacts.apis.io/uselemma/conventions/uselemma-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uselemma-conventions.yml
- group: design
  href: https://artifacts.apis.io/uselemma/errors/uselemma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uselemma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uselemma/lifecycle/uselemma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uselemma-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uselemma/conformance/uselemma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uselemma-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uselemma/authentication/uselemma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uselemma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uselemma/security/uselemma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uselemma-domain-security.yml
- group: design
  href: https://artifacts.apis.io/uselemma/data-model/uselemma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uselemma-data-model.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uselemma/llm-cost-observability
created: '2026-07-17'
description: Lemma (uselemma.ai, Forge AI Labs, Inc., Y Combinator Fall 2025) is a production monitoring and observability platform for AI agents. Teams instrument agents with the Lemma tracing SDKs (TypeScript and Python) so every agent execution becomes one trace with LLM generations, tool calls, and app-logic spans as children; Lemma then surfaces silent semantic failures, groups recurring issues with root-cause analysis, sends signed incident webhooks, and exposes the whole surface — projects, traces, issues, and learn-agent artifacts — through the Lemma Platform API and an official remote MCP server so coding agents can pull the exact runs and errors they need and fix issues in place.
image: https://uselemma.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: Lemma operates an official remote MCP server at https://api.uselemma.ai/mcp (Streamable HTTP transport), authenticated with a project API key sent as an Authorization Bearer header. It gives coding ag
  name: Lemma MCP Server
  slug: lemma
modified: '2026-07-21'
name: Lemma
nav: Providers
network: true
overview: 'Lemma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Artifacts API, Issues API, Projects API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Observability, and Monitoring.


  The Lemma catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lemma''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, authentication, and 23 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Lemma API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 6
  slug: uselemma-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.55
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 42.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uselemma/uselemma-2026-08-17T082716.png
security:
- kind: authentication
  name: Lemma Authentication
  slug: uselemma-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lemma Domain Security
  slug: uselemma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Lemma Trust Center
  slug: uselemma-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: uselemma-debug-agent-traces
  slug: uselemma-debug-agent-traces
  url: https://artifacts.apis.io/uselemma/skills/uselemma-debug-agent-traces.md
- name: lemma-tracing
  slug: uselemma-lemma-tracing
  url: https://artifacts.apis.io/uselemma/skills/uselemma-lemma-tracing.md
- name: uselemma-triage-production-issues
  slug: uselemma-triage-production-issues
  url: https://artifacts.apis.io/uselemma/skills/uselemma-triage-production-issues.md
slug: uselemma
tags:
- Company
- Artificial Intelligence
- AI Agents
- Observability
- Monitoring
- Tracing
- Developer Tools
- B2B
website: https://www.uselemma.ai
---
