---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Reown Agentic Access
  operation_count: 6
  slug: reown-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: REST API to retrieve listings of WalletGuide-approved wallets, dApps, hybrid entries, and chains, plus logo assets. Filter by chain, platform, SDK, standard, or search term.
  name: Reown Cloud Explorer API
  slug: explorer-api
- description: REST API for sending wallet push notifications via the Reown Notify protocol, plus subject/topic management.
  name: Reown Notify (Push) API
  slug: notify-api
- description: Multi-chain JSON-RPC over HTTPS used by AppKit and partners; provides on-chain reads, gas, swaps, and onramp helpers.
  name: Reown Blockchain API
  slug: blockchain-api
- baseURL: wss://relay.walletconnect.com
  baseurl_source: declared
  description: WalletConnect v2 relay network for end-to-end encrypted JSON-RPC pairing between dApps and wallets. Accessed through SDK clients only; not a direct REST surface.
  name: WalletConnect Relay (SDK-mediated)
  slug: walletconnect-protocol
- baseURL: https://api.web3modal.org/v3
  baseurl_source: declared
  description: Blockchain chains registered under CASA namespaces.
  name: Reown Chains API
  slug: reown-chains-api
- baseURL: https://api.web3modal.org/v3
  baseurl_source: declared
  description: Wallet, dApp, and hybrid directory listings.
  name: Reown Listings API
  slug: reown-listings-api
- baseURL: https://api.web3modal.org/v3
  baseurl_source: declared
  description: Logo image assets for listings.
  name: Reown Logos API
  slug: reown-logos-api
artifact_total: 20
asyncapis:
- description: 'AsyncAPI description of the Reown (formerly WalletConnect) v2 Relay WebSocket protocol. The relay is a JSON-RPC over WebSocket transport that routes end-to-end encrypted messages between paired peers '
  name: Reown / WalletConnect v2 Relay
  slug: reown-asyncapi
collections:
- collection_type: open
  name: Reown Cloud Explorer Chains API
  slug: open-reown-chains-api
- collection_type: open
  name: Reown Cloud Explorer Chains Listings API
  slug: open-reown-listings-api
- collection_type: open
  name: Reown Cloud Explorer Chains Logos API
  slug: open-reown-logos-api
- collection_type: open
  name: Reown Cloud Explorer API
  slug: open-reown
common:
- group: agent
  href: https://artifacts.apis.io/reown/agentic-access/reown-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reown-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reown/security/reown-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reown-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reown/security/reown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reown-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reown/authentication/reown-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reown-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reown-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/re-own
- group: company
  title: ''
  type: Website
  url: https://reown.com/
- group: commercial
  href: https://artifacts.apis.io/reown/plans/reown-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reown-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reown/rate-limits/reown-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reown-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reown/finops/reown-finops.yml
  title: ''
  type: FinOps
  url: finops/reown-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.reown.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://reown.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reown-com/skills
created: '2026-05-08'
description: Reown (formerly WalletConnect) provides Web3 connection infrastructure including AppKit (login + wallet integration UX), WalletConnect SDK (wallet-side), the Reown Cloud Explorer API (dApp/wallet directory), Push Notifications, and Multi-chain RPC. The WalletConnect protocol itself is SDK-mediated; Reown also exposes REST APIs for the Cloud Explorer.
finops:
- has_sources: true
  method: generated
  name: Reown Finops
  primary_unit: ''
  service_category: Web3
  slug: reown-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reown.png
layout: provider
modified: '2026-05-08'
name: Reown
nav: Providers
network: true
overview: 'Reown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including WalletConnect Relay (SDK-mediated), Chains API, Listings API, and 4 more. Tagged areas include Web3, Wallets, Wallet Connect, App Kit, and RPC.


  The Reown catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Reown''s developer surface includes authentication, engineering blog, and 11 more developer resources.'
plans:
- name: Reown Plans Pricing
  plan_count: 3
  slug: reown-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Reown Rate Limits
  slug: reown-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Reown — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: reown-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 57.1
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/reown/reown-2026-06-20T192900.png
security:
- kind: authentication
  name: Reown Authentication
  slug: reown-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reown Domain Security
  slug: reown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reown Vulnerability Disclosure
  slug: reown-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reown
tags:
- Web3
- Wallets
- Wallet Connect
- App Kit
- RPC
- Real-Time
website: https://reown.com/
---
