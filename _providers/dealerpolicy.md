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
  href: https://artifacts.apis.io/dealerpolicy/hosts/dealerpolicy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealerpolicy-hosts.yml
- group: other
  href: https://artifacts.apis.io/dealerpolicy/vendors/dealerpolicy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dealerpolicy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polly.co/terms-of-service_071426
- group: company
  title: ''
  type: Blog
  url: https://www.polly.co/polly-test-blog/blog/fugiat-nulla-pariatur
- group: auth
  href: https://artifacts.apis.io/dealerpolicy/security/dealerpolicy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealerpolicy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polly.co
- group: commercial
  href: https://artifacts.apis.io/dealerpolicy/terms/dealerpolicy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealerpolicy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealerpolicy/eligibility/dealerpolicy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealerpolicy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dealerpolicy/ai-preferences/dealerpolicy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dealerpolicy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dealerpolicy/data-license/dealerpolicy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dealerpolicy-data-license.yml
created: '2026-10-22'
description: Polly Insurance provides an embedded insurance marketplace tailored for car dealers, offering auto, home, life, and business insurance products. The platform enables dealers to present insurance options directly to customers during the car buying process, promising savings and streamlined coverage. Founded in 1983, Polly leverages partnerships with leading insurers to deliver competitive quotes and integrated policy management, aiming to simplify the insurance experience for both dealers and buyers.
image: https://www.polly.co/hubfs/Product_Step2.png
layout: provider
modified: '2026-10-22'
name: Polly Insurance
nav: Providers
network: true
overview: 'Polly Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Embedded Marketplace, Auto Dealers, Insurance Technology, and Polly.


  Polly Insurance''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealerpolicy/dealerpolicy-2026-11-03T130348.png
security:
- kind: domain-security
  name: Polly Insurance Domain Security
  slug: dealerpolicy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dealerpolicy
tags:
- Insurance
- Embedded Marketplace
- Auto Dealers
- Insurance Technology
- Polly
website: https://www.polly.co
---
