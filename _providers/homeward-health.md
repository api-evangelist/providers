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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.homewardhealth.com/press
- group: auth
  href: https://artifacts.apis.io/homeward-health/security/homeward-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homeward-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/homeward-health/llms/homeward-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homeward-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.homewardhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.homewardhealth.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homewardhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homewardhealth.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.homewardhealth.com/careers
- group: commercial
  href: https://artifacts.apis.io/homeward-health/terms/homeward-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homeward-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homeward-health/privacy/homeward-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homeward-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homeward-health/eligibility/homeward-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homeward-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/homeward-health/data-license/homeward-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/homeward-health-data-license.yml
created: '2026-07-17'
description: Homeward Health is a value-based healthcare provider founded in 2022 by former Livongo executives (CEO Dr. Jennifer Schneider) and incubated as the first investment in General Catalyst's Creation fund. Homeward is rearchitecting rural healthcare for the roughly 60 million Americans living in rural communities, taking on full financial risk for the total cost of care of Medicare Advantage members. Its hybrid care model combines telehealth visits over cellular networks, in-home remote patient monitoring, and in-person care delivered through mobile care units, in partnership with regional health plans (e.g. Priority Health), local providers, and community organizations. Homeward is a care-delivery and health-plan-partnership company rather than a developer platform; it publishes no public developer program, API, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homeward-health.png
layout: provider
modified: '2026-10-06'
name: Homeward Health
nav: Providers
network: true
overview: 'Homeward Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Rural Health, Value-Based Care, and Medicare Advantage.


  Homeward Health''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homeward-health/homeward-health-2026-07-25T221350.png
security:
- kind: domain-security
  name: Homeward Health Domain Security
  slug: homeward-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homeward-health
tags:
- Company
- Healthcare
- Rural Health
- Value-Based Care
- Medicare Advantage
- Telehealth
- Remote Patient Monitoring
- Primary Care
website: https://www.homewardhealth.com/
---
