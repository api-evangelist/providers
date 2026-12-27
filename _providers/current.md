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
api_count: 1
apis:
- description: Current does not expose a first-party public API or developer portal. The only documented, programmatic path to a member's Current account data (balances, transaction history, account and identity det
  name: Current Consumer Data Access (Aggregator-Only)
  slug: current-data-access
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://current.com/
- group: operate
  title: ''
  type: Support
  url: https://support.current.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://current.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://current.com/terms_of_service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://current.com/docs/current_privacy_policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/current
- group: auth
  href: https://artifacts.apis.io/current/security/current-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/current-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/current/terms/current-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/current-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/current/eligibility/current-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/current-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/current/ai-preferences/current-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/current-ai-preferences.yml
created: '2026-07-17'
description: Current (Finco Services, Inc.) is a New York City-based U.S. financial technology company operating a mobile-first consumer banking platform serving over six million members. Through partner banks Choice Financial Group and Cross River Bank it offers fee-free spending accounts with early direct deposit (up to two days early), fee-free overdraft, and paycheck advances; Savings Pods earning competitive APY with automated Round-Ups; the Build Card for responsible credit building without a traditional credit check; fee-free cryptocurrency trading; and teen banking accounts with parental controls and automatic allowances. Current is a technology company, not a bank. It does NOT publish a first-party public developer API or developer portal — no developer.current.com (does not resolve), current.com/developers and current.com/api return 404, and api.current.com is an undocumented mobile-app backend. Programmatic access to member account data is available only through third-party open-finance
  aggregators (Plaid), on a consumer-permissioned basis. This profile captures the company's public web, legal, and security surface and its aggregator-only data-access posture.
image: https://cdn.current.com/images/brochure-site/canonical-og-2024.jpg
layout: provider
modified: '2026-07-23'
name: Current
nav: Providers
network: true
overview: 'Current is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Neobank, Consumer Banking, and Personal Finance.


  Current''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/current/current-2026-07-25T210948.png
security:
- kind: domain-security
  name: Current Domain Security
  slug: current-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: current
tags:
- Company
- Fintech
- Neobank
- Consumer Banking
- Personal Finance
- Payments
- Credit Building
- Savings
- Mobile Banking
- United States
- Open Finance
- Aggregator Access
website: https://current.com/
---
