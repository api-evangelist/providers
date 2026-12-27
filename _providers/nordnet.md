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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.nordnet.se/security-disclosure
- group: agent
  href: https://artifacts.apis.io/nordnet/llms/nordnet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nordnet-llms.txt
- group: auth
  href: https://artifacts.apis.io/nordnet/well-known/nordnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordnet-security.txt
- group: auth
  href: https://artifacts.apis.io/nordnet/well-known/nordnet-nordnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordnet-nordnet-security.txt
- group: agent
  href: https://artifacts.apis.io/nordnet/well-known/nordnet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nordnet-well-known.yml
- group: other
  href: https://artifacts.apis.io/nordnet/hosts/nordnet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordnet-hosts.yml
- group: build
  href: https://artifacts.apis.io/nordnet/packages/nordnet-packages.yml
  title: ''
  type: SDKs
  url: packages/nordnet-packages.yml
- group: build
  href: https://artifacts.apis.io/nordnet/packages/nordnet-packages.yml
  title: ''
  type: Packages
  url: packages/nordnet-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.nordnet.se/login
- group: auth
  href: https://artifacts.apis.io/nordnet/security/nordnet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nordnet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordnet/security/nordnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nordnet.se/
- group: other
  title: ''
  type: Image
  url: https://www.nordnet.se/favicon.ico
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://nordnet.se/
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Nordnet is a leading digital brokerage and wealth management platform based in Sweden, offering a wide range of financial services including stock trading, mutual funds, ETFs, bonds, and private market investments. The platform provides intuitive tools for both private investors and professional traders, with features such as real‑time market data, portfolio analytics, and automated savings plans. Nordnet emphasizes low fees, transparent pricing, and a user‑friendly experience across web and mobile applications, serving millions of customers across the Nordics.
image: https://www.nordnet.se/static/images/nordnet-og-image.png
layout: provider
modified: '2026-10-14'
name: Nordnet
nav: Providers
network: true
overview: Nordnet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Brokerage, Wealth Management, Sweden, and Nordic.
random_paper: 2
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.6
      score: 20.0
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nordnet/nordnet-2026-11-03T140303.png
security:
- kind: domain-security
  name: Nordnet Domain Security
  slug: nordnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nordnet Vulnerability Disclosure
  slug: nordnet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nordnet
tags:
- Finance
- Brokerage
- Wealth Management
- Sweden
- Nordic
website: https://www.nordnet.se/
---
