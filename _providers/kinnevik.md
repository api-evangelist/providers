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
  href: https://artifacts.apis.io/kinnevik/hosts/kinnevik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kinnevik-hosts.yml
- group: other
  href: https://artifacts.apis.io/kinnevik/vendors/kinnevik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kinnevik-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kinnevik.com/investor-relations/press-releases/2019/pricing-of-livongos-ipo/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kinnevik.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.kinnevik.com/who-we-are/team/
- group: auth
  href: https://artifacts.apis.io/kinnevik/security/kinnevik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinnevik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinnevik.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kinnevik.com/
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Kinnevik is a Swedish investment company that builds, invests in and scales digital consumer businesses. It focuses on long‑term growth across sectors such as e‑commerce, fintech, health, and media, supporting portfolio companies with capital, expertise, and strategic guidance. The firm operates globally, managing a diversified portfolio of high‑growth ventures and public listings, and is known for its active involvement in shaping innovative business models.
layout: provider
modified: '2026-10-14'
name: Kinnevik
nav: Providers
network: true
overview: 'Kinnevik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment, Venture, Technology, and Consumer.


  Kinnevik''s developer surface includes pricing and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/kinnevik/kinnevik-2026-11-03T134425.png
security:
- kind: domain-security
  name: Kinnevik Domain Security
  slug: kinnevik-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: kinnevik
tags:
- Company
- Investment
- Venture
- Technology
- Consumer
website: https://kinnevik.com/
---
