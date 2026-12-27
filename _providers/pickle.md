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
  href: https://artifacts.apis.io/pickle/security/pickle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pickle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shoponpickle.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shoponpickle.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://help.shoponpickle.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.shoponpickle.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shoponpickle.com/pickle-terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.shoponpickle.com/auth/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shop-on-pickle
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/pickle-rent-lend-fashion/id1551736097
created: '2026-07-17'
description: Pickle is a peer-to-peer fashion rental and resale marketplace that makes closets across the United States shareable. Through its iOS app and web storefront, shoppers rent, lend, buy, and sell clothing and accessories directly from one another at a fraction of retail, with same-day local courier delivery and nationwide two-day shipping, while owners earn income on pieces they already own between wears. Founded in 2022 and headquartered in New York City, Pickle has raised roughly $20M (including a $12M Series A) from investors including Craft Ventures. The company operates a consumer marketplace with no publicly documented developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pickle.png
layout: provider
modified: '2026-07-20'
name: Pickle
nav: Providers
network: true
overview: 'Pickle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Fashion, Rentals, and Resale.


  Pickle''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pickle/pickle-2026-10-11T191929.png
security:
- kind: domain-security
  name: Pickle Domain Security
  slug: pickle-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: pickle
tags:
- Company
- Marketplace
- Fashion
- Rentals
- Resale
- Peer-to-Peer
- E-Commerce
- Consumer
website: https://shoponpickle.com
---
