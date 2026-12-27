---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: BitGo Agentic Access
  operation_count: 19
  slug: bitgo-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Addresses API from BitGo — 1 operation(s) for addresses.
  name: BitGo Addresses API
  slug: bitgo-addresses-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Enterprise API from BitGo — 1 operation(s) for enterprise.
  name: BitGo Enterprise API
  slug: bitgo-enterprise-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Keychains API from BitGo — 1 operation(s) for keychains.
  name: BitGo Keychains API
  slug: bitgo-keychains-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Policies API from BitGo — 1 operation(s) for policies.
  name: BitGo Policies API
  slug: bitgo-policies-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Staking API from BitGo — 1 operation(s) for staking.
  name: BitGo Staking API
  slug: bitgo-staking-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Trading API from BitGo — 1 operation(s) for trading.
  name: BitGo Trading API
  slug: bitgo-trading-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Transactions API from BitGo — 2 operation(s) for transactions.
  name: BitGo Transactions API
  slug: bitgo-transactions-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Transfers API from BitGo — 2 operation(s) for transfers.
  name: BitGo Transfers API
  slug: bitgo-transfers-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The User API from BitGo — 1 operation(s) for user.
  name: BitGo User API
  slug: bitgo-user-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Wallets API from BitGo — 2 operation(s) for wallets.
  name: BitGo Wallets API
  slug: bitgo-wallets-api
- baseURL: https://app.bitgo.com/api/v2
  baseurl_source: declared
  description: The Webhooks API from BitGo — 1 operation(s) for webhooks.
  name: BitGo Webhooks API
  slug: bitgo-webhooks-api
artifact_total: 31
collections:
- collection_type: open
  name: BitGo Platform Addresses API
  slug: open-bitgo-addresses-api
- collection_type: open
  name: BitGo Platform Addresses Enterprise API
  slug: open-bitgo-enterprise-api
- collection_type: open
  name: BitGo Platform Addresses Keychains API
  slug: open-bitgo-keychains-api
- collection_type: open
  name: BitGo Platform Addresses Policies API
  slug: open-bitgo-policies-api
- collection_type: open
  name: BitGo Platform Addresses Staking API
  slug: open-bitgo-staking-api
- collection_type: open
  name: BitGo Platform Addresses Trading API
  slug: open-bitgo-trading-api
- collection_type: open
  name: BitGo Platform Addresses Transactions API
  slug: open-bitgo-transactions-api
- collection_type: open
  name: BitGo Platform Addresses Transfers API
  slug: open-bitgo-transfers-api
- collection_type: open
  name: BitGo Platform Addresses User API
  slug: open-bitgo-user-api
- collection_type: open
  name: BitGo Platform Addresses Wallets API
  slug: open-bitgo-wallets-api
- collection_type: open
  name: BitGo Platform Addresses Webhooks API
  slug: open-bitgo-webhooks-api
- collection_type: open
  name: BitGo Platform API
  slug: open-bitgo
common:
- group: other
  href: https://artifacts.apis.io/bitgo/capabilities/bitgo-capability-edges.yml
  title: BitGo Business Capability Map
  type: CapabilityMap
  url: capabilities/bitgo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitgo/agentic-access/bitgo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitgo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitgo/security/bitgo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitgo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitgo/security/bitgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitgo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitgo/authentication/bitgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitgo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BitGo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitgo
- group: company
  title: ''
  type: Website
  url: https://www.bitgo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bitgo.com/
- group: commercial
  href: https://artifacts.apis.io/bitgo/plans/bitgo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitgo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitgo/rate-limits/bitgo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitgo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitgo/finops/bitgo-finops.yml
  title: ''
  type: FinOps
  url: finops/bitgo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bitgo.com/resources/blog/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/BitGo/BitGoJS/blob/25f9537315a45269f8d82d21d2fc6208f19c3fd7/modules/express/ruleset.yaml
created: '2026-07-01'
description: BitGo is an institutional digital-asset custody, wallet, staking, trading, and settlement infrastructure provider and qualified custodian. The BitGo Platform REST API v2 lets developers programmatically create and manage multi-signature and advanced-cryptography wallets, addresses, keychains, transactions and transfers, webhooks, spending policies, staking, and Go Network off-chain settlement across hundreds of coins and tokens, with an optional self-hosted Express signing proxy.
finops:
- has_sources: true
  method: generated
  name: BitGo Finops
  primary_unit: ''
  service_category: Digital Asset Custody and Infrastructure
  slug: bitgo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitgo.png
layout: provider
modified: '2026-07-01'
name: BitGo
nav: Providers
network: true
overview: 'BitGo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Addresses API, Enterprise API, Keychains API, and 8 more. Tagged areas include Digital Assets, Custody, Wallets, Blockchain, and Cryptocurrency.


  The BitGo catalog on APIs.io includes 1 Spectral governance ruleset.


  BitGo''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: BitGo Plans Pricing
  plan_count: 4
  slug: bitgo-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: BitGo Rate Limits
  slug: bitgo-rate-limits
rules:
- authorship: provider
  effective_rule_count: 22
  extends: []
  name: BitGo — bitgojs rules
  rule_count: 22
  severity_counts:
    error: 22
    hint: 0
    info: 0
    warn: 0
  slug: bitgo-bitgojs-spectral-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 19.5
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 15.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 45.5
    contract_quality: 51.9
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitgo/bitgo-2026-07-25T203154.png
security:
- kind: authentication
  name: BitGo Authentication
  slug: bitgo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BitGo Domain Security
  slug: bitgo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BitGo Vulnerability Disclosure
  slug: bitgo-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: bitgo
tags:
- Digital Assets
- Custody
- Wallets
- Blockchain
- Cryptocurrency
- Staking
- Settlement
website: https://www.bitgo.com/
---
