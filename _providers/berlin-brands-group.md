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
  href: https://artifacts.apis.io/berlin-brands-group/hosts/berlin-brands-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/berlin-brands-group-hosts.yml
- group: auth
  href: https://artifacts.apis.io/berlin-brands-group/security/berlin-brands-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berlin-brands-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.berlinbrands.de/en/
- group: company
  title: ''
  type: AboutUs
  url: https://www.berlinbrands.de/en/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.berlinbrands.de/en/about-us/contact
- group: other
  title: ''
  type: Imprint
  url: https://www.berlinbrands.de/en/about-us/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.berlinbrands.de/en/about-us/datenschutz
- group: other
  href: https://artifacts.apis.io/berlin-brands-group/privacy/berlin-brands-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/berlin-brands-group-privacy-policy.yml
coverage:
  checked: '2026-09-27'
  detail: The website https://www.berlinbrands.de/en/ returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.berlinbrands.de/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Berlin Brands Group (BBG) is a Berlin‑based holding company that creates, builds, buys and scales consumer brands globally. Founded in 2005, it operates multiple e‑commerce brands across home appliances, audio, lighting and lifestyle, employing thousands and serving European markets.
layout: provider
modified: '2026-09-27'
name: Berlin Brands Group
nav: Providers
network: true
overview: Berlin Brands Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Consumer Goods, Berlin, and Holding.
random_paper: 37
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/berlin-brands-group/berlin-brands-group-2026-10-11T101917.png
security:
- kind: domain-security
  name: Berlin Brands Group Domain Security
  slug: berlin-brands-group-domain-security
  summary_line: TLSv1.3 · HSTS
slug: berlin-brands-group
tags:
- Company
- E-Commerce
- Consumer Goods
- Berlin
- Holding
website: https://www.berlinbrands.de/en/
---
