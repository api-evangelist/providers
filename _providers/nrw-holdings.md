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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nrw-holdings/well-known/nrw-holdings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nrw-holdings-well-known.yml
- group: other
  href: https://artifacts.apis.io/nrw-holdings/hosts/nrw-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nrw-holdings-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nrw-holdings/security/nrw-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nrw-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nrw.com.au/
- group: company
  title: ''
  type: AboutUs
  url: https://nrw.com.au/about-us/
- group: company
  title: ''
  type: Newsroom
  url: https://nrw.com.au/news/
- group: other
  title: ''
  type: RSSFeed
  url: https://nrw.com.au/feed/
- group: operate
  title: ''
  type: Support
  url: https://nrw.com.au/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://nrw.com.au/investor-centre/
- group: company
  title: ''
  type: Careers
  url: https://nrw.com.au/people-careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nrw.com.au/privacy/
- group: other
  title: ''
  type: Disclaimer
  url: https://nrw.com.au/disclaimer/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nrw-holdings/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@NRW-Holdings
- group: other
  href: https://artifacts.apis.io/nrw-holdings/privacy/nrw-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nrw-holdings-privacy-policy.yml
created: '2026-10-22'
description: NRW Holdings is an ASX-listed diversified products and services group that began in Western Australia in 1994. Its businesses (NRW Civil & Mining, Golding, Fredon, Primero, Action Drill & Blast, RCR Mining Technologies, DIAB Engineering, AES Equipment Solutions and OFI) deliver engineering, manufacturing, construction, operations and maintenance services across civil, mining services, mineral processing plants, materials handling, electrical & instrumentation, HVAC and building systems. Its website publishes no public developer API, documentation or developer portal.
image: https://nrw.com.au/wp-content/uploads/2025/09/Bulk-Earthworks-NRW.jpg
layout: provider
modified: '2026-10-22'
name: NRW Holdings
nav: Providers
network: true
overview: 'NRW Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Mining Services, Civil Engineering, and Engineering.


  NRW Holdings'' developer surface includes support, YouTube channel, and 13 more developer resources.'
plans:
- name: NRW Holdings Plans Pricing
  plan_count: 0
  slug: nrw-holdings-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: NRW Holdings Rate Limits
  slug: nrw-holdings-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nrw-holdings/nrw-holdings-2026-11-03T140337.png
security:
- kind: domain-security
  name: NRW Holdings Domain Security
  slug: nrw-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nrw-holdings
tags:
- Company
- Construction
- Mining Services
- Civil Engineering
- Engineering
- Maintenance
- Australia
- ASX Listed
website: https://nrw.com.au/
---
