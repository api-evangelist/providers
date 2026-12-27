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
api_count: 1
apis:
- description: Bold Logistics is a logistics operator and NVOCC offering comprehensive ocean freight services since 2019.
  name: Bold Logistics
  slug: bold-logistics
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bold9/vendors/bold9-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bold9-vendors.yml
- group: other
  href: https://artifacts.apis.io/bold9/hosts/bold9-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bold9-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/bold9
- group: auth
  href: https://artifacts.apis.io/bold9/security/bold9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bold9-domain-security.yml
coverage:
  checked: '2026-10-02'
  detail: Bold Logistics website renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://boldlog.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: Bold9 is a company identified through secondary-market data aggregation, currently lacking a publicly accessible website or documented API endpoints. The organization appears to be a placeholder entry within the API Evangelist network, awaiting further discovery of its digital presence, services, and technical specifications. No verifiable domain or API documentation has been located as of the profiling date.
layout: provider
modified: '2026-10-02'
name: Bold9
nav: Providers
network: true
overview: Bold9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investment, Marketplace, and Private Equity.
random_paper: 34
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bold9/bold9-2026-11-03T122136.png
security:
- kind: domain-security
  name: Bold9 Domain Security
  slug: bold9-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bold9
tags:
- Company
- Finance
- Investment
- Marketplace
- Private Equity
website: https://equityzen.com/company/bold9
---
