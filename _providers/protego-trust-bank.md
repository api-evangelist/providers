---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/protego-trust-bank/plans/protego-trust-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protego-trust-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/protego-trust-bank/rate-limits/protego-trust-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/protego-trust-bank-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/protego-trust-bank/security/protego-trust-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protego-trust-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protegotrust.com/
coverage:
  checked: '2026-08-26'
  detail: Protego has no reachable web surface at all - protegotrust.com, www.protegotrust.com and protegotrust.co each terminate the TLS handshake with a fatal internal_error alert and present no certificate (Webflow proxy hosts with no provisioned certificate), plain HTTP 301s into that same dead origin, api/docs/developer subdomains do not resolve, and no developer portal, API reference or spec appears at any Protego URL in the public web archive going back to 2020.
  evidence:
  - status: 0
    url: https://www.protegotrust.com/
  - status: 0
    url: https://www.protegotrust.com/openapi.json
  - status: 0
    url: https://www.protegotrust.com/.well-known/agent-card.json
  - status: 0
    url: https://api.protegotrust.com/
  - status: 404
    url: https://pypi.org/pypi/protego-trust/json
  - status: 200
    url: https://api.github.com/orgs/protegotrust
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Protego Trust Bank is a Seattle, Washington digital-asset trust bank built for institutional clients, offering crypto-asset custody, trading, lending/borrowing and issuer services, with custody-related fiduciary services such as staking-as-a-service, protocol governance and voting, and fork and airdrop handling. Protego Trust Company received OCC conditional approval in February 2021 to convert into a national trust bank; that approval lapsed in February 2023 after pre-conversion requirements were not met. On 13 February 2026 the OCC granted parent Protego Holdings Corporation preliminary conditional approval (Corporate Decision #1366, control number 2025-Charter-342009) to charter National Digital Trust Company, Seattle. Protego''s marketing material has described API endpoints for trading and liquidity aggregation, but the company publishes no public developer portal, API reference or machine-readable contract, and as of this profile its own web properties do not complete
  a TLS handshake.'
layout: provider
modified: '2026-08-26'
name: Protego Trust Bank
nav: Providers
network: true
overview: Protego Trust Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Digital Assets, and Cryptocurrency.
plans:
- name: Protego Trust Bank Plans Pricing
  plan_count: 0
  slug: protego-trust-bank-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Protego Trust Bank Rate Limits
  slug: protego-trust-bank-rate-limits
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 20.4
      score: 3.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protego Trust Bank Domain Security
  slug: protego-trust-bank-domain-security
  summary_line: DNSSEC · DMARC
slug: protego-trust-bank
tags:
- Company
- Banking
- Financial Services
- Digital Assets
- Cryptocurrency
- Custody
- Trust Bank
- Institutional
- United States
website: https://www.protegotrust.com/
---
