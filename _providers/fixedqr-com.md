---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FixedQR Agentic Access
  operation_count: 2
  slug: fixedqr-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Generate static QR codes via API.
  name: FixedQR QR Code API
  slug: fixedqr-qr-code-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/fixedqr-com/agentic-access/fixedqr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixedqr-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fixedqr-com/plans/fixedqr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixedqr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixedqr-com/rules/fixedqr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fixedqr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fixedqr-com/errors/fixedqr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixedqr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixedqr-com/conformance/fixedqr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixedqr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixedqr-com/llms/fixedqr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixedqr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixedqr-com/mcp/fixedqr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixedqr-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fixedqr-com/hosts/fixedqr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixedqr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixedqr-com/vendors/fixedqr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixedqr-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fixedqr.com/pricing/
- group: auth
  href: https://artifacts.apis.io/fixedqr-com/authentication/fixedqr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixedqr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fixedqr-com/security/fixedqr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixedqr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixedqr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fixedqr.com/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixedqr.com/privacy/
- group: company
  title: ''
  type: About
  url: https://fixedqr.com/about/
created: '2026-11-08'
description: FixedQR provides a free, no‑sign‑up web tool that generates QR codes which never expire. Users can create QR codes for URLs, text, Wi‑Fi credentials, and contact vCards directly in the browser. The service emphasizes privacy – no tracking or analytics – and offers downloadable PNG and SVG images. An API is also available for programmatic QR code generation.
image: https://fixedqr.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at fixedqr.com.
  name: FixedQR MCP Server
  slug: fixedqr-com-mcp-yml
modified: '2026-11-08'
name: FixedQR
nav: Providers
network: true
overview: 'FixedQR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR, Generator, Free, No Sign Up, and Privacy.


  The FixedQR catalog on APIs.io includes 1 Spectral governance ruleset.


  FixedQR''s developer surface includes pricing, authentication, documentation, and 13 more developer resources.'
plans:
- name: FixedQR Plans Pricing
  plan_count: 4
  slug: fixedqr-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: FixedQR API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: fixedqr-com-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixedqr-com/fixedqr-com-2026-12-08T205728.png
security:
- kind: authentication
  name: FixedQR Authentication
  slug: fixedqr-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FixedQR Domain Security
  slug: fixedqr-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fixedqr-com
tags:
- QR
- Generator
- Free
- No Sign Up
- Privacy
website: https://fixedqr.com/
---
