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
- group: company
  title: ''
  type: Website
  url: https://www.momox.de
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.momox.de/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momox.biz/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.momox.de/fragen-und-antworten/
- group: company
  title: ''
  type: Blog
  url: https://blog.momoxfashion.com/de/
- group: auth
  href: https://artifacts.apis.io/momox/security/momox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momox-domain-security.yml
- group: other
  href: https://artifacts.apis.io/momox/privacy/momox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/momox-privacy-policy.yml
created: '2026-07-17'
description: momox SE (formerly Momox AG / Momox GmbH) is a Berlin-based re-commerce company founded by Christian Wegner in 2004 — the name stands for "Moderner Medien Online Express-Ankauf" (Modern Media Online Express Purchase). Through momox.de it buys used books, CDs, DVDs/Blu-rays and games from private sellers at fixed prices in Germany, Austria, France, Belgium and the UK, reselling them via its Medimops shop and third-party marketplaces. Its momox fashion arm (formerly ubup.com, momoxfashion.com) does the same for second-hand clothing, shoes and accessories. momox runs large logistics centres in Berlin, Leipzig and Neuenhagen bei Berlin and has handled more than 350 million articles since founding. momox is a consumer-facing re-commerce operation; it publishes no official public developer program, API portal, or SDKs. The only machine surface is an internal, undocumented mobile-app pricing endpoint (api.momox.de / api.momox.fr) that is not offered as a first-party API.
image: https://momox.biz/images/static/logoScroll.svg
layout: provider
modified: '2026-07-20'
name: Momox
nav: Providers
network: true
overview: 'Momox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recommerce, Marketplace, Secondhand, and Books.


  Momox''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/momox/momox-2026-08-07T184126.png
security:
- kind: domain-security
  name: Momox Domain Security
  slug: momox-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: momox
tags:
- Company
- Recommerce
- Marketplace
- Secondhand
- Books
- Media
- Fashion
- E-Commerce
- Sustainability
- Germany
website: https://www.momox.de
---
