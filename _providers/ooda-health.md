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
- group: other
  title: Cedar
  type: ParentCompany
  url: https://apis.io/providers/cedar/
- group: auth
  href: https://artifacts.apis.io/ooda-health/security/ooda-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ooda-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ooda-health.com/
- group: company
  title: ''
  type: Blog
  url: https://ooda-health.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ooda-health.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ooda-health.com/legal
- group: operate
  title: ''
  type: Support
  url: https://ooda-health.com/contact
- group: commercial
  href: https://artifacts.apis.io/ooda-health/terms/ooda-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ooda-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ooda-health/privacy/ooda-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ooda-health-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ooda-health/data-license/ooda-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ooda-health-data-license.yml
created: '2026-07-17'
description: OODA Health is a healthcare technology company modernizing the business of healthcare by automating administration and payments between payers, providers, and patients. Its flagship platform, OODAPay, coordinates billing across all parties to give patients a single consolidated bill while reducing provider administrative burden and bad debt; OODA Optic extends its analytics and administrative tooling. OODA Health worked with payers and health systems including Anthem, CommonSpirit Health, Blue Cross Blue Shield of Massachusetts and Arizona, Blue Shield of California, and Hill Physicians Medical Group, and was acquired by Cedar. The company was backed by Threshold Ventures. No public API, developer portal, or SDK surface has been identified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ooda-health.png
layout: provider
modified: '2026-07-20'
name: Ooda Health
nav: Providers
network: true
overview: 'Ooda Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Payments, Health Insurance, and Medical Billing.


  Ooda Health''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 8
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
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ooda-health/ooda-health-2026-08-07T190437.png
security:
- kind: domain-security
  name: Ooda Health Domain Security
  slug: ooda-health-domain-security
  summary_line: TLSv1.3
slug: ooda-health
tags:
- Company
- Healthcare
- Payments
- Health Insurance
- Medical Billing
- Revenue Cycle Management
- Fintech
website: https://ooda-health.com/
---
