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
- description: MCP endpoint requires POST only; no public OpenAPI spec.
  name: African Mutual Funds API
  slug: african-mutual-funds-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/africanmutualfunds-com/llms/africanmutualfunds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/africanmutualfunds-com-llms.txt
- group: other
  href: https://artifacts.apis.io/africanmutualfunds-com/hosts/africanmutualfunds-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/africanmutualfunds-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/africanmutualfunds-com/vendors/africanmutualfunds-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/africanmutualfunds-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.africanmutualfunds.com/Terms
- group: auth
  href: https://artifacts.apis.io/africanmutualfunds-com/security/africanmutualfunds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/africanmutualfunds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://africanmutualfunds.com/
- group: commercial
  href: https://artifacts.apis.io/africanmutualfunds-com/terms/africanmutualfunds-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/africanmutualfunds-com-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/africanmutualfunds-com/ai-preferences/africanmutualfunds-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/africanmutualfunds-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/africanmutualfunds-com/data-license/africanmutualfunds-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/africanmutualfunds-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite MCP endpoint requiring POST only.
  evidence:
  - status: 405
    url: https://www.africanmutualfunds.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: African Mutual Funds provides a weekly ranking of all Nigerian mutual funds based on public NAV filings to the SEC. The site offers returns, fund size estimates, and net flow data, along with insights into pension allocations and investment trends across Nigeria. It aggregates data from regulatory filings and presents it in an accessible format for investors, analysts, and financial professionals seeking transparent fund performance metrics.
image: https://www.africanmutualfunds.com/og.png
layout: provider
modified: '2026-10-31'
name: African Mutual Funds
nav: Providers
network: true
overview: African Mutual Funds is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Mutual Funds, Nigeria, Investment Data, and Financial Services.
random_paper: 16
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/africanmutualfunds-com/africanmutualfunds-com-2026-12-08T091456.png
security:
- kind: domain-security
  name: African Mutual Funds Domain Security
  slug: africanmutualfunds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: africanmutualfunds-com
tags:
- Finance
- Mutual Funds
- Nigeria
- Investment Data
- Financial Services
website: https://africanmutualfunds.com/
---
