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
  url: https://bekampi.com
- group: company
  title: ''
  type: About
  url: https://bekampi.com/en/about-us/
- group: company
  title: ''
  type: Blog
  url: https://bekampi.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://bekampi.com/en/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bekampi.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bekampi.com/en/privacy-policy/
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.xpertsea.insights
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/sk/app/kampi/id1644229790
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bekampi/
- group: agent
  href: https://artifacts.apis.io/kampi/llms/kampi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kampi-llms.txt
- group: auth
  href: https://artifacts.apis.io/kampi/security/kampi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kampi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kampi/terms/kampi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kampi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kampi/privacy/kampi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kampi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kampi/eligibility/kampi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kampi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kampi/data-license/kampi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kampi-data-license.yml
created: '2026-07-17'
description: Kampi is an aquaculture technology company headquartered in Samborondón, Ecuador, building an AI-powered mobile app and platform for real-time shrimp farm management. Created by the team behind XpertSea (KAMPI AQUA SOLUTIONS S.A. / XpertSea Solution Inc.), Kampi converts daily farm records into personalized guidance using machine learning, an approach it calls dynamic precision farming. The platform combines three integrated tools — Pond Vision (intelligent pond monitoring), FarmAI (predictive biomass analytics) and Farmbook (digital team integration) — to deliver biomass monitoring, biological parameter tracking, real-time alerts, harvest planning and FCR optimization from a smartphone, online or offline. Kampi is a marketing-and-mobile-app company with no public developer API, OpenAPI, or developer portal at this time; this profile captures its published web presence and a verbatim llms.txt it serves.
image: https://bekampi.com/wp-content/uploads/2025/10/Logo-Kampi-Color-scaled.webp
layout: provider
modified: '2026-07-19'
name: Kampi
nav: Providers
network: true
overview: 'Kampi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aquaculture, Shrimp Farming, Artificial Intelligence, and Machine Learning.


  Kampi''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ecuador
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kampi/kampi-2026-07-25T223442.png
security:
- kind: domain-security
  name: Kampi Domain Security
  slug: kampi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kampi
tags:
- Company
- Aquaculture
- Shrimp Farming
- Artificial Intelligence
- Machine Learning
- Mobile App
- AgTech
- Ecuador
website: https://bekampi.com
---
