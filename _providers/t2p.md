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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.t2pco.com/en
- group: auth
  href: https://artifacts.apis.io/t2p/security/t2p-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/t2p-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.t2pco.com/
- group: auth
  href: https://artifacts.apis.io/t2p/security/t2p-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t2p-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/t2p/llms/t2p-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/t2p-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.t2pco.com/en/t2p-privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.t2pco.com/en/contact-us-t2p
- group: other
  href: https://artifacts.apis.io/t2p/privacy/t2p-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/t2p-privacy-policy.yml
created: '2026-07-17'
description: T2P Co., Ltd. (DeepPocket) is a Bangkok, Thailand fintech founded in 2011 that provides comprehensive payment solutions for enterprises of all sizes. Its products include a payment gateway (cards, mobile wallets, in-store), a white-label digital wallet platform, corporate and prepaid card issuance, spend management with real-time controls, business escrow, the DeepBlok loyalty program, and the DeepPocket consumer e-wallet app for top-ups, payments, and global money transfers. T2P is backed by 500 Global, Benchachinda Holding, DTAC Accelerate, and J Ventures, and reports serving 10M+ customers and 30+ corporate clients. T2P holds PCI DSS compliance but publishes no public developer API surface; integrations are arranged directly with the company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/t2p.png
layout: provider
modified: '2026-07-21'
name: T2P
nav: Providers
network: true
overview: 'T2P is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Payment Gateway, and Digital Wallet.


  T2P''s developer surface includes support and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/t2p/t2p-2026-09-02T161656.png
security:
- kind: domain-security
  name: T2P Domain Security
  slug: t2p-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: T2P Trust Center
  slug: t2p-trust-center
  summary_line: PCI DSS
slug: t2p
tags:
- Company
- Fintech
- Payments
- Payment Gateway
- Digital Wallet
- Card Issuing
- Escrow
- Financial Services
- Thailand
website: https://www.t2pco.com/en
---
