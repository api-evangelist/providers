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
- group: company
  title: ''
  type: Website
  url: https://dltpay.com/
- group: start
  title: ''
  type: Login
  url: https://app.dltpay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dltpay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dltpay.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@dltpay
- group: auth
  href: https://artifacts.apis.io/dlt-payments/security/dlt-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dlt-payments-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dlt-payments/llms/dlt-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dlt-payments-llms.txt
created: '2026-07-17'
description: DLT Payments (DLTPAY) is a Web3 payments company offering a stablecoin wallet that enables businesses to send and receive instant payments in stablecoins across multiple blockchain networks — Ethereum, Arbitrum, Optimism, Polygon, and BNB Chain — with zero exposure to cryptocurrency price volatility. The product targets merchants and businesses that want the settlement speed and low cost of blockchain rails without the FX risk of holding volatile tokens. DLT Payments is a Techstars portfolio company. Added to the API Evangelist network and enriched from its public web surface; no public API, OpenAPI specification, or developer documentation was discovered at enrichment time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dlt-payments.png
layout: provider
modified: '2026-07-18'
name: DLT Payments
nav: Providers
network: true
overview: 'DLT Payments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and Blockchain.


  DLT Payments'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dlt-payments/dlt-payments-2026-07-25T212145.png
security:
- kind: domain-security
  name: DLT Payments Domain Security
  slug: dlt-payments-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dlt-payments
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- Blockchain
- Web3
- Wallets
- Fintech
website: https://dltpay.com/
---
