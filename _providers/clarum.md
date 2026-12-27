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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/clarum/hosts/clarum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarum-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarum/vendors/clarum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarum-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clarum/security/clarum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarum.ai
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.clarum.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Clarum automates diligence, monitoring, and reporting for private market investors. Its AI agents learn how each firm works and automate end‑to‑end processes, delivering answers in seconds. The platform structures internal data into a unified model, enabling rapid insight into deals, risk concentration, and performance, and is SOC 2 Type II certified.
image: https://clarum.ai/opengraph-image?201bf3ce778099fb
layout: provider
modified: '2026-12-14'
name: Clarum
nav: Providers
network: true
overview: Clarum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Private-Market, Diligence-Automation, and Investment Management.
random_paper: 4
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clarum Domain Security
  slug: clarum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clarum
tags:
- Company
- Artificial Intelligence
- Private-Market
- Diligence-Automation
- Investment Management
website: https://clarum.ai
---
