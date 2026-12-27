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
  type: Blog
  url: https://marathon.health/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://marathon.health/resources/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://marathon.health
- group: auth
  href: https://artifacts.apis.io/marathon-health/security/marathon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marathon-health-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://marathon.health/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marathon.health/privacy-policy-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marathon.health/privacy-policy-center
- group: operate
  title: ''
  type: Support
  url: https://marathon.health/contact
- group: commercial
  href: https://artifacts.apis.io/marathon-health/terms/marathon-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marathon-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marathon-health/privacy/marathon-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marathon-health-privacy-policy.yml
created: '2026-07-17'
description: Marathon Health is a healthcare services company delivering advanced primary care and occupational health to employers, labor unions, health plans, and brokers/consultants. It operates onsite, nearsite, and network health centers plus virtual primary care, spanning preventive care, mental health, musculoskeletal treatment, lifestyle and medication management, value-driven referrals, and population health management to improve employee health outcomes while lowering total healthcare cost. Backed by NEA. As of this enrichment pass Marathon Health publishes no public developer API, developer portal, or event/webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marathon-health.png
layout: provider
modified: '2026-10-06'
name: Marathon Health
nav: Providers
network: true
overview: 'Marathon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Primary Care, Occupational Health, and Employer Health.


  Marathon Health''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marathon-health/marathon-health-2026-07-25T230132.png
security:
- kind: domain-security
  name: Marathon Health Domain Security
  slug: marathon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marathon-health
tags:
- Company
- Digital Health
- Primary Care
- Occupational Health
- Employer Health
- Population Health
- Telehealth
- Healthcare Services
website: https://marathon.health
---
