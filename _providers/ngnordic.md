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
  href: https://artifacts.apis.io/ngnordic/hosts/ngnordic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ngnordic-hosts.yml
- group: other
  href: https://artifacts.apis.io/ngnordic/vendors/ngnordic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ngnordic-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ngnordic.com/resources/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.ngnordic.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.ngnordic.com/about/management
- group: auth
  href: https://artifacts.apis.io/ngnordic/security/ngnordic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngnordic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ngnordic.com
coverage:
  checked: '2026-12-14'
  detail: Developer portal requires sign‑in to access API specifications; all spec URLs returned 404.
  evidence:
  - status: 404
    url: https://apim-portal.api-prod.ngnordic.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-14'
description: NG Nordic is a Nordic provider of circular solutions and environmental services, tackling the urgent challenges of climate change and resource scarcity. By transforming waste into valuable resources and removing hazardous substances from circulation, they avoid emissions and protect natural ecosystems. Through reuse, collection, recycling and depollution, they scale access to circular raw materials and help decarbonize society.
image: https://media.crystallize.com/ng-nordic/25/5/30/1/ng-nordic-brand-2025-img-rw9263-1.jpeg
layout: provider
modified: '2026-12-14'
name: NG Nordic
nav: Providers
network: true
overview: NG Nordic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Circular Economy, Sustainability, Environmental Services, and Nordic.
random_paper: 12
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NG Nordic Domain Security
  slug: ngnordic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ngnordic
tags:
- Company
- Circular Economy
- Sustainability
- Environmental Services
- Nordic
website: https://ngnordic.com
---
