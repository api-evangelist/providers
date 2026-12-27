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
- group: auth
  href: https://artifacts.apis.io/silo/security/silo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesilo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.usesilo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usesilo.com/blank-6-1-1-1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usesilo.com/blank-6
- group: commercial
  href: https://artifacts.apis.io/silo/terms/silo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silo/privacy/silo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silo/eligibility/silo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silo/ai-preferences/silo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/silo/data-license/silo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silo-data-license.yml
created: '2026-07-17'
description: Silo is a cloud-based ERP platform built specifically for the fresh-produce supply chain, serving growers, packers, shippers, and distributors. The platform unifies produce operations across five modules - a diversified produce ERP, labor and asset management, payments and financial operations, EDI and traceability, and analytics and intelligence - to improve operational efficiency and financial visibility for small to midsize produce businesses. Silo is backed by a16z and Initialized Capital. As of this profile the company publishes no public developer API, SDK, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silo.png
layout: provider
modified: '2026-07-21'
name: Silo
nav: Providers
network: true
overview: 'Silo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Produce, Supply Chain, and Agriculture.


  Silo''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silo/silo-2026-09-02T155506.png
security:
- kind: domain-security
  name: Silo Domain Security
  slug: silo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silo
tags:
- Company
- ERP
- Produce
- Supply Chain
- Agriculture
- Payments
- EDI
- Traceability
- Food
- Food and Beverage
website: https://usesilo.com/
---
