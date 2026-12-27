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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/electro-optic-systems/hosts/electro-optic-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electro-optic-systems-hosts.yml
- group: auth
  href: https://artifacts.apis.io/electro-optic-systems/security/electro-optic-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electro-optic-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eos-aus.com/
- group: company
  title: ''
  type: About
  url: https://eos-aus.com/about-us/
- group: company
  title: ''
  type: Newsroom
  url: https://eos-aus.com/news/
- group: other
  title: ''
  type: Events
  url: https://eos-aus.com/events/
- group: operate
  title: ''
  type: Support
  url: https://eos-aus.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://eos-aus.com/work-with-us/
- group: company
  title: ''
  type: InvestorRelations
  url: https://eos-aus.com/investor/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eos-aus.com/privacy-policy/
- group: other
  title: ''
  type: Disclaimer
  url: https://eos-aus.com/disclaimer/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electro-optic-systems-pty-limited/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/aussie_eos
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Electro-Optic-Systems
- group: other
  href: https://artifacts.apis.io/electro-optic-systems/privacy/electro-optic-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/electro-optic-systems-privacy-policy.yml
created: '2026-10-21'
description: 'Electro Optic Systems (EOS) is an Australian defence and space systems technology company that, per its own site, has designed, manufactured and exported advanced technology systems for more than 40 years. Its product range covers remote weapon systems (R150-R800), high energy laser weapons (Apollo), UAS interceptors and AI-enabled command-and-control for layered counter-drone capability, and ground-based space control capabilities such as optical tracking telescopes, space domain awareness and satellite laser ranging. EOS publishes no public developer API, documentation or developer portal on eos-aus.com. Surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://eos-aus.com/wp-content/uploads/2023/11/logo.png
layout: provider
modified: '2026-10-21'
name: Electro Optic Systems
nav: Providers
network: true
overview: 'Electro Optic Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defence, Aerospace, Space, and Counter-Drone.


  Electro Optic Systems'' developer surface includes support, YouTube channel, and 13 more developer resources.'
plans:
- name: Electro Optic Systems Plans Pricing
  plan_count: 0
  slug: electro-optic-systems-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.12
  coverage:
    artifact_dirs: 11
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
  previous_composite: 7.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/electro-optic-systems/electro-optic-systems-2026-11-03T131401.png
security:
- kind: domain-security
  name: Electro Optic Systems Domain Security
  slug: electro-optic-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: electro-optic-systems
tags:
- Company
- Defence
- Aerospace
- Space
- Counter-Drone
- Laser Weapons
- Remote Weapon Systems
- Australia
website: https://eos-aus.com/
---
