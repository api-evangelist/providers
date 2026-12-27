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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fabletics/security/fabletics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabletics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabletics.com
- group: start
  title: ''
  type: SignUp
  url: https://www.fabletics.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabletics.com/privacy-policy
created: '2026-07-17'
description: Fabletics is an American athleisure and activewear brand co-founded in 2013 by actress Kate Hudson with Adam Goldenberg and Don Ressler under the TechStyle Fashion Group in El Segundo, California. It sells women's and men's (FL2) activewear, leggings, sports bras, accessories, the Yitty shapewear line, and Fabletics Scrubs through a VIP membership subscription model that gives members monthly credits and member pricing, operating omnichannel across its e-commerce site and a growing footprint of brick-and-mortar retail stores. As a direct-to-consumer retailer, Fabletics does not publish a public developer API; this profile captures its identity and public web surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fabletics.png
layout: provider
modified: '2026-07-19'
name: Fabletics
nav: Providers
network: true
overview: 'Fabletics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Apparel.


  Fabletics'' developer surface includes signup flow and 3 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.3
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
screenshot: https://apis.io/screenshots/fabletics/fabletics-2026-07-25T214141.png
security:
- kind: domain-security
  name: Fabletics Domain Security
  slug: fabletics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fabletics
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Apparel
- Athleisure
- Subscription
- Fashion
website: https://fabletics.com
---
