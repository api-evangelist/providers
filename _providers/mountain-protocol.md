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
  url: https://mountainprotocol.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mountainprotocol.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mountainprotocol.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mountainprotocol.com/legacy-docs/api-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mountainprotocol
- group: operate
  title: ''
  type: Support
  url: https://mountainprotocol.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.mountainprotocol.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.mountainprotocol.com/legacy-legal-docs/data-privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://docs.mountainprotocol.com/legacy-docs/security-resources
- group: agent
  href: https://artifacts.apis.io/mountain-protocol/llms/mountain-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mountain-protocol-llms.txt
- group: auth
  href: https://artifacts.apis.io/mountain-protocol/security/mountain-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mountain-protocol-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mountain-protocol/security/mountain-protocol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mountain-protocol-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/mountain-protocol/terms/mountain-protocol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mountain-protocol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mountain-protocol/privacy/mountain-protocol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mountain-protocol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mountain-protocol/eligibility/mountain-protocol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mountain-protocol-eligibility.yml
created: '2026-07-17'
description: 'Mountain Protocol is the issuer of USDM, a regulated, institutional-grade yield-bearing stablecoin backed by short-term US Treasury securities that pays daily rewards to holders through an ERC20 rebasing token. The company operated a Primary-User account platform with a private REST API for depositing and withdrawing USDM and USDC, querying account balances, and checking USDC liquidity, alongside on-chain proof-of-reserves and a smart-contract security program audited by OpenZeppelin with an Immunefi bug bounty. As of 2025 the protocol entered an orderly wind-down: the primary market closed on August 22, 2025, redemptions moved to secondary markets, and Phase 3 provides on-chain proof-of-reserves so holders can independently verify USDM backing. Backed by Multicoin Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mountain-protocol.png
layout: provider
modified: '2026-07-20'
name: Mountain Protocol
nav: Providers
network: true
overview: 'Mountain Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Stablecoins, DeFi, and Digital Assets.


  Mountain Protocol''s developer surface includes documentation, getting-started guide, API reference, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 19.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.64
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mountain-protocol/mountain-protocol-2026-08-07T184342.png
security:
- kind: domain-security
  name: Mountain Protocol Domain Security
  slug: mountain-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mountain Protocol Vulnerability Disclosure
  slug: mountain-protocol-vulnerability-disclosure
  summary_line: contact published
slug: mountain-protocol
tags:
- Company
- Web3
- Stablecoins
- DeFi
- Digital Assets
- Blockchain
- Ethereum
- Financial Services
- Yield
- Stablecoin Issuance
- Cryptocurrency
website: https://mountainprotocol.com
---
