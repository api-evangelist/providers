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
  href: https://artifacts.apis.io/bitooda/hosts/bitooda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitooda-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitooda/vendors/bitooda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitooda-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.bitooda.io/leadership/tom-nath
- group: auth
  href: https://artifacts.apis.io/bitooda/security/bitooda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitooda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitooda.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitooda.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitooda.io/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitooda
- group: other
  href: https://artifacts.apis.io/bitooda/privacy/bitooda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitooda-privacy-policy.yml
coverage:
  checked: '2026-10-14'
  detail: bitooda.io is an institutional compute/commodities brokerage marketing site whose only call to action is an Inquire form; api.bitooda.io, docs.bitooda.io and developer.bitooda.io do not resolve and contract discovery found no spec.
  evidence:
  - status: 200
    url: https://www.bitooda.io
  - status: 0
    url: https://api.bitooda.io
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: BitOoda is an institutional, AI-native brokerage and market infrastructure firm that builds markets around compute, power, infrastructure and capital, covering GPU rental rate and memory futures, energy and metals hedging, origination, structuring and price discovery for institutional clients. It publishes no public developer program or API.
layout: provider
modified: '2026-10-14'
name: BitOoda
nav: Providers
network: true
overview: BitOoda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brokerage, Financial Services, Commodities, and Compute Markets.
random_paper: 18
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitooda/bitooda-2026-11-03T121818.png
security:
- kind: domain-security
  name: BitOoda Domain Security
  slug: bitooda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitooda
tags:
- Company
- Brokerage
- Financial Services
- Commodities
- Compute Markets
- Cryptocurrency
website: https://www.bitooda.io
---
