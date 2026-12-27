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
- group: operate
  href: https://artifacts.apis.io/power-ledger/rate-limits/power-ledger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/power-ledger-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://powerledger.io/
- group: company
  title: ''
  type: About
  url: https://powerledger.io/company/about/
- group: company
  title: ''
  type: Blog
  url: https://powerledger.io/media/
- group: company
  title: ''
  type: BlogRSS
  url: https://powerledger.io/feed/
- group: operate
  title: ''
  type: Support
  url: https://powerledger.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://powerledger.io/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powerledger.io/privacy-policy/
- group: other
  title: ''
  type: Disclaimer
  url: https://powerledger.io/disclaimer/
- group: other
  title: ''
  type: Whitepaper
  url: https://powerledger.io/company/power-ledger-whitepaper/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PowerLedger
- group: build
  href: https://artifacts.apis.io/power-ledger/packages/power-ledger-packages.yml
  title: ''
  type: Packages
  url: packages/power-ledger-packages.yml
- group: agent
  href: https://artifacts.apis.io/power-ledger/llms/power-ledger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/power-ledger-llms.txt
- group: design
  href: https://artifacts.apis.io/power-ledger/lifecycle/power-ledger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/power-ledger-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/power-ledger/security/power-ledger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/power-ledger-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/power-ledger/plans/power-ledger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/power-ledger-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/power-ledger/privacy/power-ledger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/power-ledger-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Powerledger sells its energy-trading and REC platform to utilities, retailers and corporates and publishes nothing for developers — docs.powerledger.io and developer.powerledger.io do not resolve, api.powerledger.io returns a Google front-end 502 on every path including /openapi.json, and the only machine-callable endpoint the company publishes anywhere is the Solana JSON-RPC entrypoint named in its own validator README, which no longer answers now that Powerledger has moved off its own chain onto Solana mainnet.
  evidence:
  - status: 502
    url: https://api.powerledger.io/openapi.json
  - status: <no response>
    url: https://docs.powerledger.io/
  - status: <no response>
    url: https://developer.powerledger.io/
  - status: <no response>
    url: https://powr-api.mainnet.powerledger.io
  - status: 404
    url: https://powerledger.io/.well-known/api-catalog
  - status: 404
    url: https://powerledger.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Powerledger (Powerledger AG / Power Ledger Pty Ltd, Perth, Western Australia) builds software for tracking, tracing and trading renewable energy and environmental commodities. Its platform is modular and sold to utilities, retailers, network operators, generators and corporates rather than to developers: xGrid and uGrid for peer-to-peer energy trading across and behind the meter, TraceX as a marketplace for Renewable Energy Certificates and other Energy Attribute Certificates (integrated with the M-RETS and ERCOT registries), Vision and PPA Vision for 24/7 renewable portfolio and PPA tracking, plus hydrogen and EV settlement products. Powerledger originally ran its own permissioned Solana-derived chain (the Powerledger Energy Blockchain, source at github.com/PowerLedger/powr) and has since moved to Solana mainnet, where the POWR SPL token lives. As of this profile Powerledger publishes no public developer portal, API reference, or machine-readable API contract of any kind.'
image: https://powerledger.io/wp-content/uploads/2024/08/Powerledger_Logo-long_colour_digital-6.png
layout: provider
modified: '2026-08-26'
name: Powerledger
nav: Providers
network: true
overview: 'Powerledger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Energy Trading, and Environmental Commodities.


  Powerledger''s developer surface includes engineering blog, support, FAQ, and 14 more developer resources.'
plans:
- name: Powerledger Plans Pricing
  plan_count: 0
  slug: power-ledger-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Powerledger Rate Limits
  slug: power-ledger-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 13.2
      score: 6.9
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/power-ledger/power-ledger-2026-09-02T151840.png
security:
- kind: domain-security
  name: Powerledger Domain Security
  slug: power-ledger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: power-ledger
tags:
- Company
- Energy
- Renewable Energy
- Energy Trading
- Environmental Commodities
- Renewable Energy Certificates
- Blockchain
- Sustainability
- Utilities
- Carbon
- Australia
website: https://powerledger.io/
---
