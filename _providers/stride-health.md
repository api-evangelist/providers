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
  type: BlogRSS
  url: https://blog.stridehealth.com/post?format=rss
- group: auth
  href: https://artifacts.apis.io/stride-health/security/stride-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stride-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stridehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.stridehealth.com
- group: operate
  title: ''
  type: Support
  url: https://support.stridehealth.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stridehealth.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stridehealth.com/legal/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/stride-health/terms/stride-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stride-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stride-health/privacy/stride-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stride-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stride-health/eligibility/stride-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stride-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stride-health/ai-preferences/stride-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stride-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stride-health/data-license/stride-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stride-health-data-license.yml
created: '2026-07-17'
description: Stride Health is a benefits platform that helps independent, gig, and part-time workers access portable benefits that stay with the individual regardless of where or how they work. Stride connects people to affordable health, dental, vision, and life insurance, and provides tax tools, mileage/expense tracking, and savings features for the self-employed. The company reports 4.6 million independent workers served, $8+ billion saved on insurance and taxes, and 130+ partner companies. Stride operates a private B2B partner integration (embedded in partner apps such as gig-work platforms) but publishes no public developer API, API documentation, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stride-health.png
layout: provider
modified: '2026-10-06'
name: Stride Health
nav: Providers
network: true
overview: 'Stride Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Health Insurance, and Benefits.


  Stride Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stride-health/stride-health-2026-09-02T161011.png
security:
- kind: domain-security
  name: Stride Health Domain Security
  slug: stride-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stride-health
tags:
- Company
- Fintech
- Insurance
- Health Insurance
- Benefits
- Gig Economy
- Insurtech
- Tax
website: https://www.stridehealth.com/
---
