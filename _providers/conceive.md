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
  href: https://artifacts.apis.io/conceive/security/conceive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conceive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weconceive.com/
- group: start
  title: ''
  type: SignUp
  url: https://weconceive.com/login
- group: start
  title: ''
  type: Login
  url: https://weconceive.com/login
- group: operate
  title: ''
  type: Support
  url: https://weconceive.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/14Q5QvPzbHkEHl9Sw5lMclqXJhzWyebXY/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/1w-v7ori4bE1fkXVDl1I-Vi2UMMmRGDrD/
created: '2026-07-17'
description: Conceive is a telehealth platform for fertility and pregnancy support. It offers 24/7 text access to fertility and pregnancy nurses, coaches, and dietitians, personalized fertility coaching, fertility test interpretation, virtual video visits with providers, expert-led community events, and an educational library. Membership is delivered through Conceive Plus and Conceive Premium tiers. The company is a portfolio company of Kindred Ventures. As a consumer telehealth app it publishes no public developer API surface; this profile captures its published identity and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conceive.png
layout: provider
modified: '2026-07-18'
name: Conceive
nav: Providers
network: true
overview: 'Conceive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Wellness, Telehealth, Fertility, and Pregnancy.


  Conceive''s developer surface includes signup flow, support, and 5 more developer resources.'
random_paper: 4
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
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.79
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 4.7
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
screenshot: https://apis.io/screenshots/conceive/conceive-2026-07-25T210215.png
security:
- kind: domain-security
  name: Conceive Domain Security
  slug: conceive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conceive
tags:
- Company
- Health Wellness
- Telehealth
- Fertility
- Pregnancy
- Coaching
- Consumer Health
website: https://weconceive.com/
---
