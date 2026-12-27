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
- group: auth
  href: https://artifacts.apis.io/trust-token/security/trust-token-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trust-token-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trust-token/security/trust-token-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trust-token-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/trusttoken/stablecoins-bug-bounty
- group: build
  href: https://artifacts.apis.io/trust-token/packages/trust-token-packages.yml
  title: ''
  type: Packages
  url: packages/trust-token-packages.yml
- group: build
  href: https://artifacts.apis.io/trust-token/packages/trust-token-packages.yml
  title: ''
  type: SDKs
  url: packages/trust-token-packages.yml
- group: agent
  href: https://artifacts.apis.io/trust-token/llms/trust-token-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trust-token-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.archblock.com
- group: start
  title: ''
  type: Login
  url: https://app.archblock.com
- group: operate
  title: ''
  type: Support
  url: https://www.archblock.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archblock.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archblock.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trusttoken
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archblock/
- group: company
  title: ''
  type: X (Twitter)
  url: https://twitter.com/archblock_
created: '2026-07-17'
description: TrustToken, founded in San Francisco in 2017 and rebranded as Archblock in November 2022, builds infrastructure for moving institutional funds and real-world assets onto blockchain rails. The company created the TrueUSD (TUSD) stablecoin and the TrueCurrencies family, and launched TrueFi, an on-chain under-collateralized lending protocol governed by the TRU token. Today Archblock operates a marketplace and fund-tokenization platform for institutional capital at app.archblock.com, with smart contracts, audits, and bug bounty programs published through its trusttoken GitHub organization. Backed by a16z, Founders Fund, BlockTower, and Morgan Creek.
image: https://www.archblock.com/favicon.png
layout: provider
modified: '2026-07-21'
name: Trust Token
nav: Providers
network: true
overview: 'Trust Token is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stablecoins, DeFi, Blockchain, and Tokenization.


  Trust Token''s developer surface includes support and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trust-token/trust-token-2026-09-02T164413.png
security:
- kind: domain-security
  name: Trust Token Domain Security
  slug: trust-token-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trust Token Vulnerability Disclosure
  slug: trust-token-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trust-token
tags:
- Company
- Stablecoins
- DeFi
- Blockchain
- Tokenization
- Lending
- Cryptocurrency
- Fintech
website: https://www.archblock.com
---
