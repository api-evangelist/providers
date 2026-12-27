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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/layoutline-dev/llms/layoutline-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layoutline-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/layoutline-dev/well-known/layoutline-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layoutline-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/layoutline-dev/hosts/layoutline-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layoutline-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/layoutline-dev/vendors/layoutline-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layoutline-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layoutline.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layoutline.dev/privacy.html
- group: auth
  href: https://artifacts.apis.io/layoutline-dev/security/layoutline-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layoutline-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layoutline.dev/
coverage:
  checked: '2026-11-15'
  detail: No public API documentation or machine‑readable contract was found on layoutline.dev or its subdomains.
  evidence:
  - status: 404
    url: https://app.layoutline.dev/api
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: Layoutline provides a free MCP server offering AI coding agents a catalog of real‑world landing‑page layouts. Developers can select, compose, and validate layouts, ensuring each generated page is unique rather than a generic template. The platform emphasizes simplicity, no‑card sign‑up, and open access to a growing collection of layout designs.
layout: provider
modified: '2026-11-15'
name: Layoutline
nav: Providers
network: true
overview: Layoutline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Layouts, and Free.
random_paper: 18
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layoutline-dev/layoutline-dev-2026-12-08T224053.png
security:
- kind: domain-security
  name: Layoutline Domain Security
  slug: layoutline-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: layoutline-dev
tags:
- Company
- Artificial Intelligence
- MCP
- Layouts
- Free
website: https://layoutline.dev/
---
