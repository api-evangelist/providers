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
  type: BlogRSS
  url: https://blog.huma.finance/rss.xml
- group: company
  title: ''
  type: Website
  url: https://huma.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.huma.finance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/00labs
- group: start
  title: ''
  type: SignUp
  url: https://app.huma.finance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.huma.finance/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.huma.finance/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/humafinance
- group: agent
  href: https://artifacts.apis.io/huma-technologies-inc/llms/huma-technologies-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huma-technologies-inc-llms.txt
- group: build
  href: https://artifacts.apis.io/huma-technologies-inc/packages/huma-technologies-inc-packages.yml
  title: ''
  type: Packages
  url: packages/huma-technologies-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/huma-technologies-inc/packages/huma-technologies-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/huma-technologies-inc-packages.yml
- group: auth
  href: https://artifacts.apis.io/huma-technologies-inc/security/huma-technologies-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/huma-technologies-inc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.huma.finance/ecosystem-resources/security-audits
- group: auth
  href: https://artifacts.apis.io/huma-technologies-inc/security/huma-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huma-technologies-inc-domain-security.yml
created: '2026-07-17'
description: 'Huma Technologies Inc. operates Huma Finance, described as the first PayFi network — on-chain payment-finance infrastructure that connects global capital to real-world payment assets such as cross-border settlements, card payments, and payroll advances with T+0 on-chain settlement. Huma is offered in two forms: Huma (Permissionless), a retail-open protocol launched April 2025, and Huma Institutional, a permissioned protocol for licensed financial institutions accessing curated payment-financing and RWA opportunities. The protocol runs as smart contracts across Solana, EVM chains, and Stellar (Soroban), has processed over $7 billion in on-chain transactions, and is backed by partners including Solana, Circle, the Stellar Development Foundation, and Galaxy Digital. Developers integrate through the first-party @huma-finance JavaScript SDK, Solana permissionless SDK, Soroban SDK, and embeddable React widgets published on npm.'
image: https://huma.finance/favicon.ico
layout: provider
modified: '2026-10-06'
name: Huma Technologies
nav: Providers
network: true
overview: 'Huma Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pay FI, DeFi, Payments, and Lending.


  Huma Technologies'' developer surface includes documentation, signup flow, support, and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 19.5
      score: 15.3
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huma-technologies-inc/huma-technologies-inc-2026-07-25T221647.png
security:
- kind: domain-security
  name: Huma Technologies Domain Security
  slug: huma-technologies-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Huma Technologies Vulnerability Disclosure
  slug: huma-technologies-inc-vulnerability-disclosure
  summary_line: disclosure policy published
slug: huma-technologies-inc
tags:
- Company
- Pay FI
- DeFi
- Payments
- Lending
- Stablecoins
- Real World Assets
- Blockchain
- Web3
- Solana
- Stellar
- Credit Infrastructure
website: https://huma.finance
---
