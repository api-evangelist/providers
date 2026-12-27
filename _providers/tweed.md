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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Legacy marketplace/collections API — obtain a JWT with your API key and secret, then manage NFT collections and in-platform tokens for token checkout.
  name: Tweed API (V1)
  slug: tweed-api-v1
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The assets API from Tweed — 5 operation(s) for assets.
  name: Tweed Assets API
  slug: tweed-assets-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The audit-event-mappings API from Tweed — 1 operation(s) for audit-event-mappings.
  name: Tweed Audit Event Mappings API
  slug: tweed-audit-event-mappings-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The auth API from Tweed — 3 operation(s) for auth.
  name: Tweed Auth API
  slug: tweed-auth-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The blockchains API from Tweed — 4 operation(s) for blockchains.
  name: Tweed Blockchains API
  slug: tweed-blockchains-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The checkout API from Tweed — 4 operation(s) for checkout.
  name: Tweed Checkout API
  slug: tweed-checkout-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The contracts API from Tweed — 5 operation(s) for contracts.
  name: Tweed Contracts API
  slug: tweed-contracts-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The items API from Tweed — 5 operation(s) for items.
  name: Tweed Items API
  slug: tweed-items-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The payouts API from Tweed — 4 operation(s) for payouts.
  name: Tweed Payouts API
  slug: tweed-payouts-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The platform-webhooks API from Tweed — 3 operation(s) for platform-webhooks.
  name: Tweed Platform Webhooks API
  slug: tweed-platform-webhooks-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The Rate API from Tweed — 1 operation(s) for rate.
  name: Tweed Rate API
  slug: tweed-rate-api
- baseURL: https://api-v2.prod.paytweed.com
  baseurl_source: declared
  description: The tickets API from Tweed — 1 operation(s) for tickets.
  name: Tweed Tickets API
  slug: tweed-tickets-api
artifact_total: 30
asyncapis:
- description: ''
  name: Tweed Webhooks
  slug: tweed-webhooks
collections:
- collection_type: open
  name: Tweed assets API
  slug: open-tweed-assets-api
- collection_type: open
  name: Tweed assets audit-event-mappings API
  slug: open-tweed-audit-event-mappings-api
- collection_type: open
  name: Tweed assets auth API
  slug: open-tweed-auth-api
- collection_type: open
  name: Tweed assets blockchains API
  slug: open-tweed-blockchains-api
- collection_type: open
  name: Tweed assets checkout API
  slug: open-tweed-checkout-api
- collection_type: open
  name: Tweed assets contracts API
  slug: open-tweed-contracts-api
- collection_type: open
  name: Tweed assets items API
  slug: open-tweed-items-api
- collection_type: open
  name: Tweed assets payouts API
  slug: open-tweed-payouts-api
- collection_type: open
  name: Tweed assets platform-webhooks API
  slug: open-tweed-platform-webhooks-api
- collection_type: open
  name: Tweed assets Rate API
  slug: open-tweed-rate-api
- collection_type: open
  name: Tweed assets tickets API
  slug: open-tweed-tickets-api
common:
- group: other
  href: https://artifacts.apis.io/tweed/capabilities/tweed-capability-edges.yml
  title: Tweed Business Capability Map
  type: CapabilityMap
  url: capabilities/tweed-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tweed/overlays/tweed-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tweed-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.paytweed.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paytweed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paytweed.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paytweed.com/developer-tools/api/api-v2/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paytweed.com/getting-started/embedded-wallets-or-waas
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.paytweed.com/developer-tools/pricing
- group: auth
  href: https://artifacts.apis.io/tweed/authentication/tweed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tweed-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tweed/security/tweed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweed-domain-security.yml
- group: build
  href: https://artifacts.apis.io/tweed/packages/tweed-packages.yml
  title: ''
  type: Packages
  url: packages/tweed-packages.yml
- group: build
  href: https://artifacts.apis.io/tweed/packages/tweed-packages.yml
  title: ''
  type: SDKs
  url: packages/tweed-packages.yml
- group: agent
  href: https://artifacts.apis.io/tweed/mcp/tweed-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tweed-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tweed/llms/tweed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tweed-llms.txt
- group: design
  href: https://artifacts.apis.io/tweed/conformance/tweed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tweed-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.paytweed.com/getting-started/token-checkout-or-payments/legacy-token-checkout/features/aml-and-kyc-policy-overview
- group: design
  href: https://artifacts.apis.io/tweed/lifecycle/tweed-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tweed-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tweed/asyncapi/tweed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tweed-webhooks.yml
- group: start
  href: https://artifacts.apis.io/tweed/sandbox/tweed-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tweed-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tweed/conventions/tweed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tweed-conventions.yml
- group: design
  href: https://artifacts.apis.io/tweed/components/tweed-components.yml
  title: ''
  type: Components
  url: components/tweed-components.yml
- group: design
  href: https://artifacts.apis.io/tweed/data-model/tweed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tweed-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tweed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Tweed is an Accel-backed embedded-crypto platform offering Wallet-as-a-Service and NFT/token checkout APIs. Platforms embed self-custodial wallets (social login recovery, EIP-1193 EVM provider) and sell fungible and non-fungible tokens to buyers paying by card, Apple Pay, or Google Pay, with fiat, native, or stablecoin settlement across 12+ chains including Ethereum, Polygon, Base, Solana, and Tezos. A REST API (V2) manages contracts, items, payouts, checkouts, and HMAC-signed webhooks; note the marketing site and dashboard host were unreachable as of July 2026 while the docs, API, and npm SDKs remain live.
image: https://2034179314-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FgQyCg5IN7Cv6AnUUpGl2%2Ficon%2F7r4C3KWx4NfmxABWz0oa%2FIcon-Square_Black-4x.jpeg?alt=media&token=55a8df5f-9429-454e-b864-52cb0bea5e25
layout: provider
modified: '2026-07-21'
name: Tweed
nav: Providers
network: true
overview: 'Tweed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Assets API, Audit Event Mappings API, Auth API, and 9 more. Tagged areas include Company, Payments, Cryptocurrency, Wallets, and NFT.


  The Tweed catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tweed''s developer surface includes documentation, API reference, getting-started guide, pricing, authentication, sandbox, and 17 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Tweed API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 4
  slug: tweed-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 46.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tweed/tweed-2026-09-02T164612.png
security:
- kind: authentication
  name: Tweed Authentication
  slug: tweed-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Tweed Domain Security
  slug: tweed-domain-security
  summary_line: DNSSEC · DMARC
skill_count: 3
skills:
- name: Catalog and sell a token with Tweed
  slug: tweed-catalog-and-sell-token
  url: https://artifacts.apis.io/tweed/skills/tweed-catalog-and-sell-token.md
- name: Manage Tweed platform webhooks
  slug: tweed-manage-platform-webhooks
  url: https://artifacts.apis.io/tweed/skills/tweed-manage-platform-webhooks.md
- name: Run a token checkout with Tweed
  slug: tweed-run-a-checkout
  url: https://artifacts.apis.io/tweed/skills/tweed-run-a-checkout.md
slug: tweed
tags:
- Company
- Payments
- Cryptocurrency
- Wallets
- NFT
- Blockchain
- Web3
- Checkout
website: https://www.paytweed.com/
---
