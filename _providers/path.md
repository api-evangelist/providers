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
  href: https://artifacts.apis.io/path/hosts/path-hosts.yml
  title: ''
  type: Hosts
  url: hosts/path-hosts.yml
- group: other
  href: https://artifacts.apis.io/path/vendors/path-vendors.yml
  title: ''
  type: Vendors
  url: vendors/path-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pathcrypto.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pathcrypto.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.pathcrypto.com/blog
- group: auth
  href: https://artifacts.apis.io/path/security/path-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/path-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pathcrypto.com
- group: other
  title: ''
  type: Image
  url: https://cdn.prod.website-files.com/62a0c3db69e9f31272bb38a0/632a5c2ad7c654f6c4be73ab_Path-256x256.jpg
- group: commercial
  href: https://artifacts.apis.io/path/terms/path-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/path-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/path/privacy/path-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/path-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/path/eligibility/path-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/path-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/path/data-license/path-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/path-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.pathcrypto.com
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Path Crypto is an SEC‑registered financial advisory firm offering crypto investing and portfolio management services. It provides managed crypto portfolios, a self‑directed wallet, and institutional solutions, guiding clients through regulated cryptocurrency investment strategies.
layout: provider
modified: '2026-10-12'
name: Path
nav: Providers
network: true
overview: 'Path is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Financial Services, Investment, Portfolio Management, and SEC Registered.


  Path''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.95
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
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/path/path-2026-11-03T140958.png
security:
- kind: domain-security
  name: Path Domain Security
  slug: path-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: path
tags:
- Cryptocurrency
- Financial Services
- Investment
- Portfolio Management
- SEC Registered
website: https://www.pathcrypto.com
---
