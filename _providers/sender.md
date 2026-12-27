---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://senderwallet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.senderwallet.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.senderwallet.io/api-reference/near
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.senderwallet.io/guide/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@sender.org
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@senderlabs
- group: agent
  href: https://artifacts.apis.io/sender/llms/sender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sender-llms.txt
- group: design
  href: https://artifacts.apis.io/sender/conventions/sender-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sender-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sender/authentication/sender-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sender-authentication.yml
- group: design
  href: https://artifacts.apis.io/sender/lifecycle/sender-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sender-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sender/lifecycle/sender-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sender-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sender/errors/sender-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sender-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sender/conformance/sender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sender-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sender/security/sender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sender-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sender/security/sender-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sender-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://senderwallet.io/securityreport
created: '2026-07-17'
description: 'Sender (Sender Wallet, by Sender Labs / SENDER TECH LIMITED) is a self-custody multi-chain Web3 wallet for NEAR, Ethereum and all EVM-compatible chains (Polygon, BNB Chain, Arbitrum, Optimism, Avalanche, Scroll, zkSync Era, TON and 20+ networks), shipping as a Chrome/Brave/Edge browser extension and iOS and Android apps. For developers, Sender exposes an injected browser-provider API: dApps detect the wallet on window.sender.near / window.sender.ethereum (with legacy window.near support), request sign-in / account access, and sign and broadcast transactions. The Ethereum provider follows EIP-1193 and EIP-1102; NEAR exposes requestSignIn, signAndSendTransaction and request. The wallet is audited by SlowMist and runs a bug bounty. Surfaced as a portfolio company of Pantera Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sender.png
layout: provider
modified: '2026-07-21'
name: Sender
nav: Providers
network: true
overview: 'Sender is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Web3, and Blockchain.


  Sender''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 19.5
      score: 19.5
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 19.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sender/sender-2026-09-02T154837.png
security:
- kind: authentication
  name: Sender Authentication
  slug: sender-authentication
  summary_line: wallet-connect · 2 schemes
- kind: domain-security
  name: Sender Domain Security
  slug: sender-domain-security
  summary_line: DNSSEC
- kind: vulnerability-disclosure
  name: Sender Vulnerability Disclosure
  slug: sender-vulnerability-disclosure
  summary_line: contact published
slug: sender
tags:
- Company
- Cryptocurrency
- Wallets
- Web3
- Blockchain
- Ethereum
- NEAR
- DeFi
- Self-Custody
website: https://senderwallet.io/
---
