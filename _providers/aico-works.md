---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant give aico.works jobs (research briefs with cited sources and desk tasks, batch runs on the Chief of Staff plan), check running jobs, read re
  name: aico.works MCP Server
  slug: aico-works-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aico-works/rate-limits/aico-works-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aico-works-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aico-works/plans/aico-works-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aico-works-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aico-works/conventions/aico-works-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aico-works-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aico-works/authentication/aico-works-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aico-works-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aico-works/scopes/aico-works-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aico-works-scopes.yml
- group: design
  href: https://artifacts.apis.io/aico-works/conformance/aico-works-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aico-works-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aico-works/llms/aico-works-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aico-works-llms.txt
- group: agent
  href: https://artifacts.apis.io/aico-works/mcp/aico-works-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aico-works-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aico-works/well-known/aico-works-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aico-works-well-known.yml
- group: other
  href: https://artifacts.apis.io/aico-works/hosts/aico-works-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aico-works-hosts.yml
- group: build
  href: https://artifacts.apis.io/aico-works/integrations/aico-works-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aico-works-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aico-works/vendors/aico-works-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aico-works-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aico-works/security/aico-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aico-works-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aico.works/
- group: docs
  title: ''
  type: Documentation
  url: https://aico.works/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aico.works/pricing
- group: operate
  title: ''
  type: Support
  url: https://aico.works/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aico.works/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aico.works/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aico.works/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aico.works/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aico.works/mcp
  - status: 200
    url: https://aico.works
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'aico.works is an independent AI coworker for one person or a small team: it runs research briefs with cited sources, written reports from a CSV, XLSX or PDF, and desk tasks such as drafting replies, summaries, status updates and agendas, either on demand or as daily, weekly or monthly routines. Jobs are priced in credits per finished job, and a remote MCP server (OAuth only, no API keys) lets Claude, ChatGPT, Cursor, VS Code, Codex and Windsurf give it jobs, read results and list routines.'
image: https://aico.works/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aico.works over streamable HTTP requiring OAuth; 6 tools listed.
  name: aico.works MCP server
  slug: aico-works
modified: '2026-12-24'
name: aico.works
nav: Providers
network: true
overview: 'aico.works is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Assistant, Artificial Intelligence, MCP, and Research.


  aico.works'' developer surface includes authentication, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: aico.works Plans Pricing
  plan_count: 10
  slug: aico-works-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: aico.works Rate Limits
  slug: aico-works-rate-limits
scopes:
- name: aico.works Scopes
  scope_count: 4
  slug: aico-works-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 17.9
      score: 32.9
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: aico.works Authentication
  slug: aico-works-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: aico.works Domain Security
  slug: aico-works-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aico-works
tags:
- Company
- AI Assistant
- Artificial Intelligence
- MCP
- Research
- Reporting
- Productivity
- Automation
website: https://aico.works/
---
