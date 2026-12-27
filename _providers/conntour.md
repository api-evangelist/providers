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
  href: https://artifacts.apis.io/conntour/security/conntour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conntour-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conntour.com
- group: company
  title: ''
  type: About
  url: https://www.conntour.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.conntour.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.conntour.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.conntour.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conntour.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conntour.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/conntour/terms/conntour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conntour-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conntour/privacy/conntour-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conntour-privacy-policy.yml
created: '2026-07-17'
description: Conntour is an Israeli AI video-intelligence company building a natural-language search engine for security camera systems. Its vision and language models let operators search any camera feed in plain language to find any object, person, or situation in real time, raise automatic alerts, and investigate recorded footage in seconds — turning passive surveillance into active intelligence. Unlike legacy analytics that depend on preset object or motion definitions, Conntour's models scale to thousands of concurrent feeds (up to roughly 50 feeds per consumer GPU such as an Nvidia RTX 4090) and deploy fully on-premises, in the cloud, or in a hybrid mix, either augmenting existing VMS/security systems or serving as a standalone surveillance platform. Founded in 2024 by Matan Goldner and Tomer Kola, the company serves intelligence agencies, homeland security, law enforcement, military and defense, transportation, and enterprise customers. It raised a $7M seed round in March 2026 led
  by General Catalyst, with participation from Y Combinator, SV Angel, and Liquid 2 Ventures.
image: https://conntour.com/og-image.png
layout: provider
modified: '2026-07-18'
name: Conntour
nav: Providers
network: true
overview: 'Conntour is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Intelligence, Computer Vision, Physical Security, and Surveillance.


  Conntour''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conntour/conntour-2026-07-25T210303.png
security:
- kind: domain-security
  name: Conntour Domain Security
  slug: conntour-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conntour
tags:
- Company
- Video Intelligence
- Computer Vision
- Physical Security
- Surveillance
- Artificial Intelligence
- Video Analytics
- Public Safety
website: https://www.conntour.com
---
