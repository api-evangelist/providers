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
  href: https://artifacts.apis.io/getsapien-com/hosts/getsapien-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsapien-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsapien-com/vendors/getsapien-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsapien-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sapien.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://sapien.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sapien.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sapien.ai/solutions/pricing-analysis-software
- group: company
  title: ''
  type: Newsroom
  url: https://sapien.ai/news
- group: company
  title: ''
  type: Blog
  url: https://sapien.ai/blog
- group: auth
  href: https://artifacts.apis.io/getsapien-com/security/getsapien-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsapien-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getsapien.com/
- group: commercial
  href: https://artifacts.apis.io/getsapien-com/terms/getsapien-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getsapien-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getsapien-com/privacy/getsapien-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getsapien-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getsapien-com/eligibility/getsapien-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getsapien-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getsapien-com/ai-preferences/getsapien-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getsapien-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getsapien-com/data-license/getsapien-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getsapien-com-data-license.yml
created: '2026-10-24'
description: Sapien provides an intelligent engine that analyzes financial and operational data to help businesses make decisions. It connects to existing systems and lets finance, operations, and analytics teams build dashboards, run scenario planning, and uncover profitability insights. The platform serves companies in manufacturing, retail, hospitality, logistics, healthcare, and consumer sectors.
image: https://sapien.ai/opengraph-image
layout: provider
modified: '2026-10-24'
name: Sapien
nav: Providers
network: true
overview: 'Sapien is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Analytics, Artificial Intelligence, Manufacturing, and Retail.


  Sapien''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsapien-com/getsapien-com-2026-11-03T132753.png
security:
- kind: domain-security
  name: Sapien Domain Security
  slug: getsapien-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getsapien-com
tags:
- Finance
- Analytics
- Artificial Intelligence
- Manufacturing
- Retail
- Healthcare
website: https://www.getsapien.com/
---
