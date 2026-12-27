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
  url: https://get.simplyinsured.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://get.simplyinsured.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/simplyinsured/security/simplyinsured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplyinsured-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplyinsured.com/
- group: company
  title: ''
  type: Blog
  url: https://www.simplyinsured.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.simplyinsured.com/s/
- group: start
  title: ''
  type: Login
  url: https://www.simplyinsured.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplyinsured.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplyinsured.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/simplyinsured/terms/simplyinsured-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simplyinsured-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simplyinsured/privacy/simplyinsured-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simplyinsured-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simplyinsured/eligibility/simplyinsured-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simplyinsured-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simplyinsured/ai-preferences/simplyinsured-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simplyinsured-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simplyinsured/data-license/simplyinsured-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simplyinsured-data-license.yml
created: '2026-07-17'
description: SimplyInsured is a small-business health insurance brokerage and online enrollment platform. It aggregates medical, dental, and vision plans from major carriers, provides unbiased plan recommendations, and lets small employers compare, quote, and enroll their teams entirely online at no cost to the business. Founded in 2012 and backed by Y Combinator, SimplyInsured is frequently embedded as the health-insurance offering inside partner payroll and HR platforms. As of this enrichment pass the company exposes a consumer-facing web application and a support/help surface but publishes no public developer API, SDKs, OpenAPI, or developer portal.
image: https://21756504.fs1.hubspotusercontent-na1.net/hubfs/21756504/SI%20-%20Photography%20and%20Graphics/OpenGraph%20Images/SI_OG_img.jpeg
layout: provider
modified: '2026-10-06'
name: Simplyinsured
nav: Providers
network: true
overview: 'Simplyinsured is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Insurance, Employee Benefits, and Small Business.


  Simplyinsured''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplyinsured/simplyinsured-2026-09-02T155554.png
security:
- kind: domain-security
  name: Simplyinsured Domain Security
  slug: simplyinsured-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: simplyinsured
tags:
- Company
- Health Insurance
- Insurance
- Employee Benefits
- Small Business
- Insurtech
- Health Benefits
website: https://www.simplyinsured.com/
---
