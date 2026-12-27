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
- description: MCP (Machine Connect Protocol) API for accessing titanium product data and services.
  name: Titanium MCP
  slug: titanium-mcp
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/titanium-net/hosts/titanium-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/titanium-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/titanium-net/vendors/titanium-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/titanium-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/titanium-net/security/titanium-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titanium-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://titanium.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://titanium.net/portal
- group: docs
  title: ''
  type: Documentation
  url: https://titanium.net/mcp
- group: company
  title: ''
  type: Blog
  url: https://titanium.net/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://titanium.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://titanium.net/contact
created: '2026-11-26'
description: Standard Titanium Co. is a Chinese manufacturer and supplier of titanium mill products, including pipes, fittings, sheets, coils, and wire. The company serves industries such as aerospace, chemical, medical, and oil & gas, offering a range of certified products and custom solutions. It provides a knowledge base, standards, and certifications like ISO‑9001 and AS9100D, and invites enquiries through its online portal.
layout: provider
modified: '2026-11-26'
name: Standard Titanium Co.
nav: Providers
network: true
overview: 'Standard Titanium Co. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Metals, Titanium, Supplier, and China.


  Standard Titanium Co.''s developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Standard Titanium Co. Domain Security
  slug: titanium-net-domain-security
  summary_line: TLSv1.3
slug: titanium-net
tags:
- Manufacturing
- Metals
- Titanium
- Supplier
- China
website: https://titanium.net/
---
