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
  href: https://artifacts.apis.io/perseus-mining/well-known/perseus-mining-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perseus-mining-well-known.yml
- group: other
  href: https://artifacts.apis.io/perseus-mining/hosts/perseus-mining-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perseus-mining-hosts.yml
- group: other
  href: https://artifacts.apis.io/perseus-mining/vendors/perseus-mining-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perseus-mining-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perseus-mining/security/perseus-mining-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perseus-mining-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perseusmining.com/
- group: operate
  title: ''
  type: Support
  url: https://perseusmining.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perseusmining.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perseusmining.com/supplier-terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perseus-mining-limited/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/perseusmining
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCdl1vwjcblC4qhwPBsS4Rig
- group: other
  href: https://artifacts.apis.io/perseus-mining/privacy/perseus-mining-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perseus-mining-privacy-policy.yml
created: '2026-10-22'
description: 'Perseus Mining Limited is an Australian, ASX-listed (ASX: PRU) gold producer, developer and explorer focused on Africa. It operates three gold mines - Edikan in Ghana, and Sissingué and Yaouré in Côte d''Ivoire - and is developing the Nyanzaga Gold Project in Tanzania. Its website (perseusmining.com) publishes corporate, operations, sustainability and investor information (ASX announcements, reports, presentations); no public developer API, API documentation or developer portal was found on the site. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026).'
image: https://perseusmining.com/wp-content/uploads/2021/08/perseus-mining-logo-inverted-rgb-1500px@72ppi.png
layout: provider
modified: '2026-10-22'
name: Perseus Mining
nav: Providers
network: true
overview: 'Perseus Mining is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Natural Resources, and Australia.


  Perseus Mining''s developer surface includes support, YouTube channel, and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - anz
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perseus-mining/perseus-mining-2026-11-03T141145.png
security:
- kind: domain-security
  name: Perseus Mining Domain Security
  slug: perseus-mining-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: perseus-mining
tags:
- Company
- Mining
- Gold
- Natural Resources
- Australia
- Africa
- ASX Listed
website: https://perseusmining.com/
---
