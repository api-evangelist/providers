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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/evolution-mining/well-known/evolution-mining-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evolution-mining-well-known.yml
- group: other
  href: https://artifacts.apis.io/evolution-mining/hosts/evolution-mining-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evolution-mining-hosts.yml
- group: other
  href: https://artifacts.apis.io/evolution-mining/vendors/evolution-mining-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evolution-mining-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evolution-mining/security/evolution-mining-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolution-mining-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evolutionmining.com/
- group: company
  title: ''
  type: About
  url: https://evolutionmining.com/about-us/
- group: company
  title: ''
  type: Newsroom
  url: https://evolutionmining.com/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://evolutionmining.com/investor-centre/
- group: other
  title: ''
  type: Sustainability
  url: https://evolutionmining.com/sustainability/
- group: company
  title: ''
  type: Careers
  url: https://evolutionmining.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://evolutionmining.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evolutionmining.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evolutionmining.com/documents/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evolution-mining/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@evolutionmining_au
- group: commercial
  href: https://artifacts.apis.io/evolution-mining/terms/evolution-mining-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evolution-mining-terms-of-service.yml
created: '2026-10-21'
description: 'Evolution Mining Ltd (ASX: EVN) is an Australian-headquartered gold miner that describes itself as a leading, globally relevant gold company operating mines in Australia and Canada, including Cowal, Ernest Henry, Mt Rawdon, Mungari, Northparkes and Red Lake. Its website (evolutionmining.com; evolutionmining.com.au redirects there) publishes an investor centre with ASX announcements, reports and an Interactive Analyst Centre, plus sustainability disclosures, news and careers. No public developer API, documentation or developer portal was found on its site. It was surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://evolutionmining.com/wp-content/uploads/2025/11/mgo_enviros_35-scaled.jpg?wsr
layout: provider
modified: '2026-10-21'
name: Evolution Mining
nav: Providers
network: true
overview: 'Evolution Mining is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Copper, and Natural Resources.


  Evolution Mining''s developer surface includes support, YouTube channel, and 14 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evolution-mining/evolution-mining-2026-11-03T131709.png
security:
- kind: domain-security
  name: Evolution Mining Domain Security
  slug: evolution-mining-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evolution-mining
tags:
- Company
- Mining
- Gold
- Copper
- Natural Resources
- Australia
- Canada
- ASX Listed
website: https://evolutionmining.com/
---
