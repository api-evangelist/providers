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
  href: https://artifacts.apis.io/eksab/security/eksab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eksab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eksab.com
- group: start
  title: ''
  type: SignUp
  url: https://eksab.com/register
- group: start
  title: ''
  type: Login
  url: https://eksab.com/login
- group: operate
  title: ''
  type: Support
  url: https://eksab.com/contact
- group: company
  title: ''
  type: Blog
  url: https://eksab.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://eksab.com/store/coins
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eksab.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monolith.eksab.com/privacy.html
- group: company
  title: ''
  type: Careers
  url: https://yallaeksab.freshteam.com/jobs
- group: commercial
  href: https://artifacts.apis.io/eksab/terms/eksab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eksab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eksab/eligibility/eksab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eksab-eligibility.yml
created: '2026-07-17'
description: Eksab is a Cairo-based daily fantasy sports and football-prediction platform for the MENA region. Founded in 2017 by Aly Mahmoud, it lets fans predict the scores and outcomes of live football matches, earn points based on the accuracy of their picks, and win prizes through free and paid competitions. The platform has grown to over 700,000 registered users making more than a million picks each month, and in 2022 became the exclusive fantasy sports partner of the Egyptian Premier League. Eksab is backed by 500 Global (500 Startups), 4DX Ventures, and others across roughly $3.7M in seed funding. This profile is maintained in the API Evangelist network; Eksab is a consumer mobile/web product and does not currently publish a public developer API surface.
image: https://eksab.com/icon-512x512.png
layout: provider
modified: '2026-07-19'
name: Eksab
nav: Providers
network: true
overview: 'Eksab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Sports, Daily Fantasy Sports, Sports, and Gaming.


  Eksab''s developer surface includes signup flow, support, engineering blog, pricing, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eksab/eksab-2026-07-25T213039.png
security:
- kind: domain-security
  name: Eksab Domain Security
  slug: eksab-domain-security
  summary_line: TLSv1.2 · DMARC
slug: eksab
tags:
- Company
- Fantasy Sports
- Daily Fantasy Sports
- Sports
- Gaming
- Predictions
- Football
- Egypt
- MENA
website: https://eksab.com
---
