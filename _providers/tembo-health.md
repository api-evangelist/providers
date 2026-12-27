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
  url: https://tembo.health/
- group: company
  title: ''
  type: Blog
  url: https://www.tembo.health/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tembo.health/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tembo.health/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tembo.health/privacy-policy
- group: auth
  href: https://artifacts.apis.io/tembo-health/security/tembo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tembo-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tembo-health/llms/tembo-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tembo-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tembo-health/terms/tembo-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tembo-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tembo-health/privacy/tembo-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tembo-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tembo-health/eligibility/tembo-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tembo-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tembo-health/ai-preferences/tembo-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tembo-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tembo-health/data-license/tembo-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tembo-health-data-license.yml
created: '2026-07-17'
description: Tembo Health is a telemedicine practice (founded 2018) that partners with skilled nursing facilities and senior living communities to deliver 24/7 virtual specialty and urgent care to elderly residents. Its board-certified clinicians provide treat-in-place emergency medicine, psychiatry, cardiology, and dementia care, reducing avoidable ER transfers by roughly 75 percent, and the company works with senior-care operators and EHR platforms such as PointClickCare. Tembo Health is a healthcare services provider and does not currently publish a public developer API, SDK, or documentation surface; this profile captures its identity, security posture, and public web properties.
image: https://cdn.prod.website-files.com/6594408174542c29b7beefa3/659f26f3a743ce41edea48a4_Untitled%20design.png
layout: provider
modified: '2026-07-21'
name: Tembo Health
nav: Providers
network: true
overview: 'Tembo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Senior Care, and Dementia Care.


  Tembo Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/tembo-health/tembo-health-2026-09-02T163037.png
security:
- kind: domain-security
  name: Tembo Health Domain Security
  slug: tembo-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tembo-health
tags:
- Company
- Healthcare
- Telehealth
- Senior Care
- Dementia Care
- Skilled Nursing
website: https://tembo.health/
---
