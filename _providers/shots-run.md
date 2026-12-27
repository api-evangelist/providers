---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Shots Agentic Access
  operation_count: 1
  slug: shots-run-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Hosted MCP endpoint for generating App Store screenshots, app icons, screenshot localization, and ASO listing copy.
  name: Shots MCP API
  slug: shots-mcp-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/shots-run/agentic-access/shots-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shots-run-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shots-run/plans/shots-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shots-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shots-run/rules/shots-run-rules.yml
  title: ''
  type: Spectral
  url: rules/shots-run-rules.yml
- group: design
  href: https://artifacts.apis.io/shots-run/errors/shots-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shots-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shots-run/conformance/shots-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shots-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shots-run/llms/shots-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shots-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/shots-run/mcp/shots-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shots-run-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shots-run/well-known/shots-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shots-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/shots-run/hosts/shots-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shots-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/shots-run/vendors/shots-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shots-run-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shots-run/scopes/shots-run-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shots-run-scopes.yml
- group: auth
  href: https://artifacts.apis.io/shots-run/authentication/shots-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shots-run-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shots-run/security/shots-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shots-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shots.run/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shots.run/studio
- group: docs
  title: ''
  type: Documentation
  url: https://shots.run/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://shots.run/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shots.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shots.run/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://shots.run/openapi.json
  - status: 401
    url: https://shots.run/api/mcp
  - status: 200
    url: https://shots.run/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Shots is an AI-powered App Store screenshot generator that creates localized screenshots, app icons, and ASO copy for iPhone, iPad, Android, and Apple Watch. Users can generate up to 3 free screenshots and one app without a credit card, leveraging real App Store listings to produce production‑ready assets across 50 locales. The service operates via an MCP server and integrates with coding agents like Codex, Claude, Cursor, and Gemini.
image: https://shots.run/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at shots.run requiring OAuth.
  name: Shots MCP Server
  slug: shots-run-mcp-yml
modified: '2026-11-24'
name: Shots
nav: Providers
network: true
overview: 'Shots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, App Store, Screenshot Generator, Localization, and MCP.


  The Shots catalog on APIs.io includes 1 Spectral governance ruleset.


  Shots'' developer surface includes authentication, documentation, pricing, and 16 more developer resources.'
plans:
- name: Shots Plans Pricing
  plan_count: 2
  slug: shots-run-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Shots API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: shots-run-rules
scopes:
- name: Shots Scopes
  scope_count: 1
  slug: shots-run-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 25.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shots Authentication
  slug: shots-run-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Shots Domain Security
  slug: shots-run-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: shots-run
tags:
- Artificial Intelligence
- App Store
- Screenshot Generator
- Localization
- MCP
website: https://shots.run/
---
