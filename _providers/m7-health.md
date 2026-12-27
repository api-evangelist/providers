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
  url: https://www.m7health.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.m7health.com/
- group: company
  title: ''
  type: Blog
  url: https://www.m7health.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.m7health.com/request-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.m7health.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.m7health.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/m7-health/security/m7-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m7-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/m7-health/terms/m7-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/m7-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/m7-health/privacy/m7-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/m7-health-privacy-policy.yml
created: '2026-07-17'
description: M7 Health is an AI-powered workforce operations platform for healthcare, focused on nurse scheduling and labor optimization. The platform forecasts staffing demand, auto-balances schedules, fills open shifts, and deploys staff to close coverage gaps while reducing premium labor spend, administrative burden, and nurse turnover across hospitals and health systems. Surfaced as a portfolio company of threshold-ventures and enriched by the API Evangelist pipeline; no public developer or API surface was found — the product is delivered as an enterprise SaaS engaged via a sales demo.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/m7-health.png
layout: provider
modified: '2026-07-20'
name: M7 Health
nav: Providers
network: true
overview: 'M7 Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Nurse Scheduling, Workforce Management, and Labor Optimization.


  M7 Health''s developer surface includes support, engineering blog, signup flow, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/m7-health/m7-health-2026-07-25T225807.png
security:
- kind: domain-security
  name: M7 Health Domain Security
  slug: m7-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: m7-health
tags:
- Company
- Healthcare
- Nurse Scheduling
- Workforce Management
- Labor Optimization
- Staffing
- Artificial Intelligence
website: https://www.m7health.com/
---
