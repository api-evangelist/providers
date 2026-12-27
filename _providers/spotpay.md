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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/spotpay/security/spotpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotpay.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.spotpay.ai/download
created: '2026-07-17'
description: SpotPay is a global neobank that operates as a stablecoin-based global bank account, letting users hold, send, receive, and spend money anywhere in the world from a single identity-verified digital wallet without a traditional bank account. The service settles payments on blockchain rails using stablecoins and pairs the wallet with the SpotPay Calypso debit card plus Apple Pay and Google Pay support, and lets merchants accept QR-code payments with instant settlement. Founded by Zsika Phillip (CEO, ex-Google) and Thomas Cesare-Herriau (CTO, ex-Brex), SpotPay is a Y Combinator Winter 2026 company operating across 40+ countries and registered as a Money Services Business with FinCEN in the United States. As of this enrichment pass SpotPay is a consumer mobile-app product with no public API, developer portal, SDKs, or OpenAPI surface; api.spotpay.ai serves only the app's private backend.
image: https://www.spotpay.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.spotpay.ai over HTTP.
  name: SpotPay MCP Server
  slug: spotpay
modified: '2026-07-21'
name: SpotPay
nav: Providers
network: true
overview: 'SpotPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Neobank, Stablecoins, and Blockchain.


  SpotPay''s developer surface includes signup flow and 2 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 7.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spotpay/spotpay-2026-09-02T160600.png
security:
- kind: domain-security
  name: SpotPay Domain Security
  slug: spotpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotpay
tags:
- Company
- Payments
- Neobank
- Stablecoins
- Blockchain
- Fintech
- Digital Wallet
- Cross-Border Payments
- Y Combinator
website: https://www.spotpay.ai/
---
