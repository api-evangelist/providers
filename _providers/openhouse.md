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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/openhouse/security/openhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openhouse.school
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openhouse.study/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openhouse.study/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:hello@openhouse.study
- group: commercial
  href: https://artifacts.apis.io/openhouse/terms/openhouse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openhouse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openhouse/privacy/openhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openhouse-privacy-policy.yml
created: '2026-07-17'
description: Openhouse is a network of neighborhood children's learning centres in Bangalore and Kolkata, India, describing itself as a "Third Space" for children — neither home nor school, but a sanctuary for curiosity. It runs preschool programs for ages 1-6, a Parent-Toddler Club for ages 1-3, and Excel extracurriculars (robotics, public speaking, music, art and design) for ages 3-5+, built around a learning-by-doing philosophy. The consumer-facing website (openhouse.school, formerly openhouse.study) is a marketing and enrollment surface; the only network-visible technical surface is a private app backend health endpoint at api.openhouse.study. Openhouse was surfaced as a portfolio company of Accel and added to the API Evangelist network for enrichment. It publishes no public developer API, OpenAPI, SDKs, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openhouse.png
layout: provider
modified: '2026-07-20'
name: Openhouse
nav: Providers
network: true
overview: 'Openhouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Early Childhood, and Preschool.


  Openhouse''s developer surface includes support and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openhouse/openhouse-2026-08-07T190610.png
security:
- kind: domain-security
  name: Openhouse Domain Security
  slug: openhouse-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openhouse
tags:
- Company
- Consumer
- Education
- Early Childhood
- Preschool
- Childcare
- India
website: https://openhouse.school
---
