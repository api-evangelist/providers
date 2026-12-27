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
  url: https://lumosity.com
- group: company
  title: ''
  type: Blog
  url: https://www.lumosity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.lumosity.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.lumosity.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumosity.com/legal/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumosity.com/legal/privacy_policy
- group: auth
  href: https://artifacts.apis.io/lumosity/security/lumosity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumosity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lumosity/terms/lumosity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumosity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumosity/privacy/lumosity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumosity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumosity/eligibility/lumosity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumosity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lumosity/data-license/lumosity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumosity-data-license.yml
created: '2026-07-17'
description: Lumosity is a consumer brain-training platform built by Lumos Labs that offers cognitive games and personalized daily workouts targeting memory, attention, problem solving, flexibility, and processing speed. The service adapts difficulty to individual performance, tracks progress over time, and is delivered through the web and iOS/Android mobile apps. Backed by Norwest Venture Partners, the company was surfaced through VC-portfolio discovery; probing its public surface found no developer portal, public API, or documented programmatic integration — it is a direct-to-consumer product with no API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumosity.png
layout: provider
modified: '2026-07-20'
name: Lumosity
nav: Providers
network: true
overview: 'Lumosity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain Training, Cognitive Training, Consumer App, and Health and Wellness.


  Lumosity''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/lumosity/lumosity-2026-07-25T225720.png
security:
- kind: domain-security
  name: Lumosity Domain Security
  slug: lumosity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumosity
tags:
- Company
- Brain Training
- Cognitive Training
- Consumer App
- Health and Wellness
- Mobile
- Games
website: https://lumosity.com
---
