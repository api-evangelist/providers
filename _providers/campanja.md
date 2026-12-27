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
- group: auth
  href: https://artifacts.apis.io/campanja/security/campanja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/campanja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://campanja.com
coverage:
  checked: '2026-08-12'
  detail: Campanja was acquired by [24]7.ai in August 2015 and fully absorbed; campanja.com is now a mail-only registered domain with no A or AAAA record, so it does not resolve over HTTPS at all, and its one surviving subdomain (docs.campanja.com) is a dangling Google CNAME that 404s on every path.
  evidence:
  - note: 'curl (6) Could not resolve host: campanja.com — no A/AAAA record'
    status: 0
    url: https://campanja.com/
  - note: DNS resolution failure, no request sent
    status: 0
    url: https://campanja.com/.well-known/security.txt
  - note: dangling legacy CNAME to ghs.google.com; Google 404 page on every path
    status: 404
    url: http://docs.campanja.com/
  - status: 404
    url: http://docs.campanja.com/openapi.json
  - note: 0 results — no first-party packages on npm, PyPI, RubyGems, crates.io or Packagist
    status: 200
    url: https://registry.npmjs.org/-/v1/search?text=campanja
  reason: defunct
  state: none
created: '2026-07-17'
description: Campanja was a Stockholm-based advertising-technology company founded in 2010 that built a high-frequency paid-search bid-optimization engine. Its platform placed millions of automated bids per day across Google AdWords, Google Shopping, and Yahoo/Bing search campaigns, using real-time tracking and predictive big-data modeling to improve return on ad spend for large online advertisers while cutting media cost. Campanja raised a $5M Series A (Hoxton Ventures, DFJ Esprit) and was acquired by [24]7.ai in 2015, where its technology was folded into the [24]7 Customer Acquisition Cloud. The independent company is effectively defunct and campanja.com no longer resolves to a live site. This profile was surfaced as a 500 Global portfolio lead and processed by the API Evangelist enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/campanja.png
layout: provider
modified: '2026-09-15'
name: Campanja
nav: Providers
network: true
overview: Campanja is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Search Advertising, and Bid Management.
random_paper: 27
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Campanja Domain Security
  slug: campanja-domain-security
  summary_line: no transport/DNS hardening detected
slug: campanja
tags:
- Company
- Advertising
- AdTech
- Search Advertising
- Bid Management
- Marketing Technology
- PPC
- Sweden
- Defunct
website: https://campanja.com
---
