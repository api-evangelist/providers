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
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API providing Hedera transaction, token and NFT data as documented on the developer reference page.
  name: FOMOx API
  slug: fomox-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fomox-io/llms/fomox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fomox-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fomox-io/a2a/fomox-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fomox-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/fomox-io/hosts/fomox-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fomox-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fomox-io/vendors/fomox-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fomox-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fomox.io/news
- group: auth
  href: https://artifacts.apis.io/fomox-io/security/fomox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fomox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fomox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fomox.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fomox.io/privacy-shield
- group: other
  title: ''
  type: Whitepaper
  url: https://fomox.io/whitepaper
created: '2026-11-08'
description: FOMOx is a community‑driven Hedera ecosystem explorer and toolkit offering wallet analytics, NFT and token tracing, games, and on‑chain data insights. Built by Hedera enthusiasts, it provides read‑only access to transaction details across multiple networks without requiring accounts or API keys. The platform emphasizes security, provably‑fair gaming, and open feedback loops, aiming to make blockchain data understandable for anyone.
layout: provider
modified: '2026-11-08'
name: FOMOx
nav: Providers
network: true
overview: 'FOMOx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain Analytics, Wallet Intelligence, NFT Tracing, Transaction Summaries, and Forensics.


  FOMOx''s developer surface includes documentation and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 9.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fomox-io/fomox-io-2026-12-08T210338.png
security:
- kind: domain-security
  name: FOMOx Domain Security
  slug: fomox-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fomox-io
tags:
- Blockchain Analytics
- Wallet Intelligence
- NFT Tracing
- Transaction Summaries
- Forensics
- Crypto Explorer
website: https://fomox.io/
---
