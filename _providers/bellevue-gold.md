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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/bellevue-gold/well-known/bellevue-gold-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bellevue-gold-well-known.yml
- group: other
  href: https://artifacts.apis.io/bellevue-gold/hosts/bellevue-gold-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bellevue-gold-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bellevue-gold/security/bellevue-gold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bellevue-gold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bellevuegold.com.au/
- group: company
  title: ''
  type: About
  url: https://bellevuegold.com.au/company/
- group: company
  title: ''
  type: InvestorRelations
  url: https://bellevuegold.com.au/investor-centre/
- group: company
  title: ''
  type: Newsroom
  url: https://bellevuegold.com.au/media/
- group: other
  title: ''
  type: Sustainability
  url: https://bellevuegold.com.au/sustainability/
- group: operate
  title: ''
  type: Support
  url: https://bellevuegold.com.au/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bellevuegold.com.au/wp-content/uploads/2026/08/Privacy-Policy-1.pdf
- group: other
  title: ''
  type: Disclaimer
  url: https://bellevuegold.com.au/disclaimer/
- group: company
  title: ''
  type: Careers
  url: https://bellevuegold.elmotalent.com.au/careers/careers/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bellevuegold/
- group: other
  title: ''
  type: X
  url: https://twitter.com/BellevueGold
- group: other
  href: https://artifacts.apis.io/bellevue-gold/privacy/bellevue-gold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bellevue-gold-privacy-policy.yml
created: '2026-10-21'
description: 'Bellevue Gold Limited (ASX: BGL) is an Australian gold producer that 100% owns and operates the high-grade Bellevue Gold Project, located about 40km northwest of Leinster in the Eastern Goldfields of Western Australia. The project hosts an Indicated and Inferred Mineral Resource of 2.7Moz at 8.6g/t gold and a Probable Ore Reserve of 1.0Moz, and is powered by a renewable-energy-led power station. The company''s public web presence (bellevuegold.com.au) covers corporate, investor, sustainability and media information; no public developer API, documentation or developer portal was found.'
image: https://bellevuegold.com.au/wp-content/uploads/2023/05/logo.png
layout: provider
modified: '2026-10-21'
name: Bellevue Gold
nav: Providers
network: true
overview: 'Bellevue Gold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gold Mining, Mining, Australia, and ASX Listed.


  Bellevue Gold''s developer surface includes support and 14 more developer resources.'
plans:
- name: Bellevue Gold Plans Pricing
  plan_count: 0
  slug: bellevue-gold-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Bellevue Gold Rate Limits
  slug: bellevue-gold-rate-limits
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
    artifact_dirs: 12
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
screenshot: https://apis.io/screenshots/bellevue-gold/bellevue-gold-2026-11-03T121645.png
security:
- kind: domain-security
  name: Bellevue Gold Domain Security
  slug: bellevue-gold-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bellevue-gold
tags:
- Company
- Gold Mining
- Mining
- Australia
- ASX Listed
- Western Australia
- Natural Resources
website: https://bellevuegold.com.au/
---
