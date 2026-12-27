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
  href: https://artifacts.apis.io/deep-yellow/hosts/deep-yellow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deep-yellow-hosts.yml
- group: auth
  href: https://artifacts.apis.io/deep-yellow/security/deep-yellow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deep-yellow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepyellow.com.au/
- group: company
  title: ''
  type: AboutUs
  url: https://deepyellow.com.au/about-us/
- group: operate
  title: ''
  type: Support
  url: https://deepyellow.com.au/contact-us/
- group: company
  title: ''
  type: InvestorRelations
  url: https://deepyellow.com.au/investor-centre/
- group: company
  title: ''
  type: News
  url: https://deepyellow.com.au/investor-centre/asx-announcements/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deep-yellow-limited/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/DeepYellowLtd
created: '2026-10-21'
description: 'Deep Yellow Limited is an Australian uranium company listed on the ASX (DYL), with secondary listings on the Namibian Stock Exchange (NSX: DYL) and OTC Markets (DYLLF), describing its aim as becoming a tier-one, low-cost uranium producer. Its portfolio includes the Tumas and Omahola projects and the Nova and Yellow Dune joint ventures in Namibia, plus the Mulga Rock project in Western Australia and the Alligator River project and Cooper Creek JV in the Northern Territory. Its site (deepyellow.com.au) is a corporate and investor-relations site; no public developer portal, API documentation or API product was found on it. The company was surfaced via the API Evangelist harvest backlog (australia-apidays-2026).'
image: https://deepyellow.com.au/wp-content/uploads/DeepYellowLimitedLogo.png
layout: provider
modified: '2026-10-21'
name: Deep Yellow
nav: Providers
network: true
overview: 'Deep Yellow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Uranium, Energy, and Australia.


  Deep Yellow''s developer surface includes support, product news, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.25
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - namibia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deep-yellow/deep-yellow-2026-11-03T130417.png
security:
- kind: domain-security
  name: Deep Yellow Domain Security
  slug: deep-yellow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deep-yellow
tags:
- Company
- Mining
- Uranium
- Energy
- Australia
- Namibia
- ASX Listed
website: https://deepyellow.com.au/
---
