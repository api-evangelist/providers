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
  href: https://artifacts.apis.io/cylib/security/cylib-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cylib-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cylib.de
- group: company
  title: ''
  type: Blog
  url: https://www.cylib.de/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.cylib.de/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/67e1131f5d44a2645fbf7222/692d6d667d6b508c1da732a0_251201_Privicy%20Note.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/67e1131f5d44a2645fbf7222/69202b40c482990d93b3356b_251113_General%20Terms%20%26%20Conditions%20of%20Sale%2C%20Delivery%20and%20Performance.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cylib/
- group: commercial
  href: https://artifacts.apis.io/cylib/terms/cylib-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cylib-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cylib/privacy/cylib-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cylib-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cylib/eligibility/cylib-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cylib-eligibility.yml
created: '2026-07-17'
description: Cylib is a German battery recycling company founded in 2022 as a spinoff from RWTH Aachen University, headquartered in Aachen, Germany. It transforms end-of-life lithium-ion batteries, production scrap, and black mass back into critical raw materials, recovering lithium, graphite, nickel, cobalt, and manganese through a proprietary, largely water-based hydrometallurgical process that the company reports achieves over 90% recycling efficiency with an ~80% reduced carbon footprint versus primary extraction, powered by 100% renewable electricity. The company is backed by Speedinvest and other investors. Cylib operates as an industrial cleantech / circular-economy materials business and does not currently publish a developer program, public API, developer portal, SDKs, or other software integration surface; this profile was added to the API Evangelist network as a portfolio-lead stub and carries only identity and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cylib.png
layout: provider
modified: '2026-07-18'
name: Cylib
nav: Providers
network: true
overview: 'Cylib is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Recycling, Lithium-Ion, Circular Economy, and Cleantech.


  Cylib''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/cylib/cylib-2026-07-25T211046.png
security:
- kind: domain-security
  name: Cylib Domain Security
  slug: cylib-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cylib
tags:
- Company
- Battery Recycling
- Lithium-Ion
- Circular Economy
- Cleantech
- Critical Raw Materials
- Sustainability
- Germany
website: https://cylib.de
---
