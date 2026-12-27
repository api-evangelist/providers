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
  href: https://artifacts.apis.io/tradefeedr/hosts/tradefeedr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradefeedr-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradefeedr/vendors/tradefeedr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradefeedr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tradefeedr/security/tradefeedr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradefeedr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradefeedr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tradefeedr.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://www.tradefeedr.com/platform
- group: company
  title: ''
  type: Blog
  url: https://www.tradefeedr.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradefeedr.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradefeedr.com/legal
- group: commercial
  href: https://artifacts.apis.io/tradefeedr/terms/tradefeedr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradefeedr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradefeedr/privacy/tradefeedr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradefeedr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradefeedr/eligibility/tradefeedr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradefeedr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tradefeedr/data-license/tradefeedr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradefeedr-data-license.yml
created: '2026-10-21'
description: Tradefeedr provides a unified API platform that aggregates and normalizes trading data from multiple liquidity providers, exchanges, and market participants. By offering standardized data, metrics, and analytics, it enables traders, brokers, and financial institutions to gain deeper insights, improve market efficiency, and streamline workflows across the trading ecosystem.
layout: provider
modified: '2026-10-21'
name: Tradefeedr
nav: Providers
network: true
overview: 'Tradefeedr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Trading, Analytics, and Platform.


  Tradefeedr''s developer surface includes documentation, API reference, engineering blog, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradefeedr/tradefeedr-2026-11-03T144953.png
security:
- kind: domain-security
  name: Tradefeedr Domain Security
  slug: tradefeedr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradefeedr
tags:
- Finance
- Data
- Trading
- Analytics
- Platform
website: https://tradefeedr.com/
---
