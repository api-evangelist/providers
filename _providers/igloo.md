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
  href: https://artifacts.apis.io/igloo/security/igloo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igloo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iglooinsure.com/
- group: company
  title: ''
  type: Blog
  url: https://iglooinsure.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contents.iglooinsure.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contents.iglooinsure.com/termsofservice
- group: company
  title: ''
  type: About
  url: https://iglooinsure.com/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iglooinsure
- group: commercial
  href: https://artifacts.apis.io/igloo/terms/igloo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igloo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igloo/privacy/igloo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igloo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/igloo/eligibility/igloo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/igloo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/igloo/ai-preferences/igloo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/igloo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/igloo/data-license/igloo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/igloo-data-license.yml
created: '2026-07-17'
description: 'Igloo is a full-stack insurtech firm headquartered in Singapore and operating across six Southeast Asian markets (Singapore, Indonesia, the Philippines, Thailand, Malaysia, and Vietnam). It makes insurance simple, accessible, and affordable by embedding coverage into the platforms consumers already use, working with 100+ partners across e-commerce, telecommunications, banking, logistics, and lifestyle (including Shopee, Foodpanda, GCash, AIS, and Siam Commercial Bank). Its product line spans motor, mobile phone, travel, pet, personal accident, cyber, loan protection, e-commerce purchase protection, and blockchain-powered weather-index insurance. Igloo also ships technology platforms for the insurance value chain: Igloo Agent (agency management), Igloo Consumer (direct-to-consumer marketplace), Igloo Partner (affinity distribution), Ignite (digital agent platform), and the Turbo Core insurance operations system. Integration is offered through a partner-facing API program rather
  than a public self-serve developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/igloo.png
layout: provider
modified: '2026-07-19'
name: igloo
nav: Providers
network: true
overview: 'igloo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Insurance, Insurtech, and Embedded Insurance.


  igloo''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igloo/igloo-2026-07-25T222055.png
security:
- kind: domain-security
  name: igloo Domain Security
  slug: igloo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: igloo
tags:
- Company
- Financial Services
- Insurance
- Insurtech
- Embedded Insurance
- Southeast Asia
- Distribution
website: https://iglooinsure.com/
---
