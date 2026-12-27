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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/g7-company/hosts/g7-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g7-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/g7-company/vendors/g7-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g7-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/g7-company/security/g7-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g7-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-02'
  detail: The provider's documentation is a JavaScript‑rendered HTML site with no publicly available machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Nasdaq Private Market (NPM) is a technology platform that provides liquidity solutions for private company shareholders, enabling buying, selling, and trading of private company stock. It offers a suite of products including tender offers, secondary market transactions, and equity administration tools, serving institutional investors, accredited individuals, and employee shareholders. NPM also delivers data intelligence, valuation services, and a mobile app for managing private market investments.
layout: provider
modified: '2026-12-02'
name: Nasdaq Private Market
nav: Providers
network: true
overview: Nasdaq Private Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Private-Market, Liquidity, Equity, Finance, and Technology.
random_paper: 2
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 5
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/g7-company/g7-company-2026-12-08T211225.png
security:
- kind: domain-security
  name: Nasdaq Private Market Domain Security
  slug: g7-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: g7-company
tags:
- Private-Market
- Liquidity
- Equity
- Finance
- Technology
website: https://www.nasdaqprivatemarket.com/
---
