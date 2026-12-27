---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/quality-qr-app/security/quality-qr-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/quality-qr-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/quality-qr-app/llms/quality-qr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quality-qr-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/quality-qr-app/mcp/quality-qr-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quality-qr-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/quality-qr-app/well-known/quality-qr-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quality-qr-app-security.txt
- group: agent
  href: https://artifacts.apis.io/quality-qr-app/well-known/quality-qr-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quality-qr-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/quality-qr-app/hosts/quality-qr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quality-qr-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/quality-qr-app/vendors/quality-qr-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quality-qr-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quality-qr-app/security/quality-qr-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quality-qr-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quality-qr-app/security/quality-qr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quality-qr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quality-qr.app/
coverage:
  checked: '2026-11-22'
  detail: Provider only offers an MCP endpoint requiring POST, no OpenAPI or other machine-readable contract found.
  evidence:
  - status: 405
    url: https://quality-qr.app/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quality QR provides an ethical, free‑forever QR code generation service with both static and dynamic codes. It offers a REST API for programmatic QR creation, real‑time analytics, custom styling, and edge‑deployed performance, all without hidden fees or expiration.
layout: provider
mcp_servers:
- description: Remote MCP server at quality-qr.app.
  name: Quality QR MCP Server
  slug: quality-qr-app-mcp-yml
modified: '2026-11-22'
name: Quality QR
nav: Providers
network: true
overview: Quality QR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Ethical, Free, Analytics, and Company.
random_paper: 15
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quality QR Domain Security
  slug: quality-qr-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Quality QR Vulnerability Disclosure
  slug: quality-qr-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quality-qr-app
tags:
- QR Codes
- Ethical
- Free
- Analytics
- Company
website: https://quality-qr.app/
---
