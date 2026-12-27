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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.kenley.ai/security
- group: other
  href: https://artifacts.apis.io/kenley/hosts/kenley-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenley-hosts.yml
- group: other
  href: https://artifacts.apis.io/kenley/vendors/kenley-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kenley-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kenley.ai/security
- group: auth
  href: https://artifacts.apis.io/kenley/security/kenley-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kenley-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kenley/security/kenley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kenley.ai/
coverage:
  checked: '2026-12-18'
  detail: No public developer documentation or machine‑readable API contract was found on kenley.ai or its API subdomains.
  evidence:
  - status: 404
    url: https://api.kenley.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Kenley provides enterprise search, AI research agents, and business‑critical automation tools tailored for consulting and professional services firms. Their platform enables firms to discover insights across data, automate workflows, and augment decision‑making with advanced AI capabilities, transforming how consulting teams operate and deliver value to clients.
image: https://answergrid.b-cdn.net/kenley-website-preview-image.jpg
layout: provider
modified: '2026-12-18'
name: Kenley
nav: Providers
network: true
overview: Kenley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise Search, Consulting, and Automation.
random_paper: 8
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 8.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kenley Domain Security
  slug: kenley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kenley Trust Center
  slug: kenley-trust-center
  summary_line: SOC 2, GDPR
slug: kenley
tags:
- Company
- Artificial Intelligence
- Enterprise Search
- Consulting
- Automation
website: https://kenley.ai/
---
