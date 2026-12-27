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
  href: https://artifacts.apis.io/lemonilo/hosts/lemonilo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemonilo-hosts.yml
- group: other
  href: https://artifacts.apis.io/lemonilo/vendors/lemonilo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lemonilo-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lemonilo
- group: auth
  href: https://artifacts.apis.io/lemonilo/security/lemonilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemonilo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lemonilo.com/
coverage:
  checked: '2026-12-05'
  detail: The provider's website https://lemonilo.com/ returns a static HTML page with no developer documentation or API references.
  evidence:
  - status: 200
    url: https://lemonilo.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Lemonilo is a Brazilian health‑focused e‑commerce company that offers a curated selection of natural, organic, and sustainably sourced food products. Founded to make healthy eating accessible, Lemonilo provides a digital marketplace, subscription services, and educational content to help consumers adopt better nutrition habits while supporting local producers and environmentally friendly practices.
layout: provider
modified: '2026-12-05'
name: Lemonilo
nav: Providers
network: true
overview: Lemonilo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, E-Commerce, Health, and Sustainability.
random_paper: 23
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.81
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
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemonilo/lemonilo-2026-12-08T224341.png
security:
- kind: domain-security
  name: Lemonilo Domain Security
  slug: lemonilo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lemonilo
tags:
- Company
- Food
- E-Commerce
- Health
- Sustainability
- Brazil
website: https://lemonilo.com/
---
