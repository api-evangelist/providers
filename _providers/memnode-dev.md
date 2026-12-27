---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: memnode Agentic Access
  operation_count: 5
  slug: memnode-dev-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Browser-side control API for hosted Memnode workspaces.
  name: Dashboard API
  slug: dashboard-api
artifact_total: 7
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://memnode.dev/docs/remote-mcp
- group: agent
  href: https://artifacts.apis.io/memnode-dev/agentic-access/memnode-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memnode-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/memnode-dev/plans/memnode-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memnode-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memnode-dev/rules/memnode-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/memnode-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/memnode-dev/json-ld/memnode-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memnode-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/memnode-dev/vocabulary/memnode-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memnode-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memnode-dev/data-model/memnode-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memnode-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/memnode-dev/errors/memnode-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memnode-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memnode-dev/conformance/memnode-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memnode-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memnode-dev/llms/memnode-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memnode-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/memnode-dev/a2a/memnode-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/memnode-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/memnode-dev/well-known/memnode-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memnode-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/memnode-dev/hosts/memnode-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memnode-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/memnode-dev/vendors/memnode-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memnode-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/memnode-dev/packages/memnode-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/memnode-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/memnode-dev/packages/memnode-dev-packages.yml
  title: ''
  type: Packages
  url: packages/memnode-dev-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://memnode.dev/support
- group: auth
  title: ''
  type: Security
  url: https://memnode.dev/agents/security
- group: start
  title: ''
  type: Login
  url: https://memnode.dev/auth/signin
- group: auth
  href: https://artifacts.apis.io/memnode-dev/authentication/memnode-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memnode-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/memnode-dev/security/memnode-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memnode-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memnode.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://memnode.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://memnode.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://memnode.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memnode.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memnode.dev/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://memnode.dev/openapi.json
  - status: 401
    url: https://api.memnode.dev/mcp
  - status: 200
    url: https://memnode.dev/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Memnode provides persistent, inspectable memory for AI agents through a hosted API and a local MCP server. It enables agents to recall, record, and lineage data with provenance, supporting use cases like coding assistants, support bots, and research workflows. The platform offers both SaaS and self‑hosted options, with token‑based authentication, scoped access, and transparent pricing. Memnode aims to replace ad‑hoc vector stores with structured, queryable memory, improving reliability and auditability for AI‑driven applications.
jsonld:
- class_count: 1
  name: Memnode Dev Context
  property_count: 3
  slug: memnode-dev-context
layout: provider
modified: '2026-11-18'
name: memnode
nav: Providers
network: true
overview: 'memnode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Agents, and Platform.


  The memnode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  memnode''s developer surface includes getting-started guide, support, authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: memnode Plans Pricing
  plan_count: 4
  slug: memnode-dev-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: memnode API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: memnode-dev-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 35.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memnode-dev/memnode-dev-2026-12-08T230715.png
security:
- kind: authentication
  name: memnode Authentication
  slug: memnode-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: memnode Domain Security
  slug: memnode-dev-domain-security
  summary_line: TLSv1.3
slug: memnode-dev
tags:
- Company
- Artificial Intelligence
- Memory
- Agents
- Platform
website: https://memnode.dev/
---
