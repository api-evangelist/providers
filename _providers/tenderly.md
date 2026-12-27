---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Core REST API for managing Tenderly projects including smart contract simulations, alerts, Web3 Actions, contract management, wallet tracking, and virtual test environments.
  name: Tenderly REST API
  slug: tenderly-rest-api
- description: Dry-run Ethereum and EVM transactions before execution to preview outcomes including asset and balance changes, gas estimates, decoded traces, state diffs, and human-readable error messages across 100
  name: Tenderly Simulation API
  slug: tenderly-simulation-api
- description: Provision and manage production-mirroring virtual blockchain environments with state sync, unlimited faucets, cheatcodes, cross-chain bridge simulation, and a shareable block explorer for safe dapp de
  name: Tenderly Virtual TestNets REST API
  slug: tenderly-virtual-testnets-rest-api
- description: Production-grade JSON-RPC node infrastructure supporting 80+ EVM networks including Ethereum, Arbitrum, Optimism, Polygon, Base, BSC, and Avalanche with built-in simulation, smart multi-region routing
  name: Tenderly Node RPC
  slug: tenderly-node-rpc
- description: Configure real-time on-chain event monitoring for smart contracts and wallets, and route alert notifications to email, Slack, Discord, webhooks, PagerDuty, and Web3 Actions.
  name: Tenderly Alerts API
  slug: tenderly-alerts-api
- description: Deploy and manage serverless JavaScript/TypeScript functions triggered by on-chain or off-chain events, enabling custom monitoring automation, incident response, and backend integrations without manag
  name: Tenderly Web3 Actions API
  slug: tenderly-web3-actions-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/tenderly/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenderly/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://tenderly.co
- group: auth
  href: https://artifacts.apis.io/tenderly/security/tenderly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenderly-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://tenderly.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tenderly.co
- group: commercial
  title: ''
  type: Pricing
  url: https://tenderly.co/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://docs.tenderly.co/tenderly-plans
- group: start
  title: ''
  type: Signup
  url: https://dashboard.tenderly.co/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.tenderly.co/login
- group: company
  title: ''
  type: Blog
  url: https://blog.tenderly.co
- group: operate
  title: ''
  type: Status
  url: https://status.tenderly.co
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tenderly
- group: build
  title: ''
  type: CLI
  url: https://github.com/Tenderly/tenderly-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Tenderly/tenderly-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenderly.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenderly.co/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://tenderly.co/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TenderlyApp
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/fBvDJYR
- group: auth
  title: ''
  type: Authentication
  url: https://docs.tenderly.co/other/platform-access/how-to-generate-api-access-tokens
- group: commercial
  href: https://artifacts.apis.io/tenderly/terms/tenderly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenderly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenderly/privacy/tenderly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenderly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenderly/eligibility/tenderly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenderly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tenderly/data-license/tenderly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tenderly-data-license.yml
created: '2026-06-13'
description: Tenderly is a Web3 development platform offering smart contract debugging, transaction simulation, virtual test environments, node RPC infrastructure, alerting, Web3 Actions serverless functions, and gas profiling across 80+ EVM-compatible blockchain networks.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenderly.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tenderly.co over HTTP.
  name: Tenderly MCP Server
  slug: tenderly
modified: '2026-09-16'
name: Tenderly
nav: Providers
network: true
overview: 'Tenderly is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 5 more. Tagged areas include Web3, Blockchain, Smart Contracts, Ethereum, and EVM.


  Tenderly''s developer surface includes developer portal, documentation, pricing, signup flow, engineering blog, status page, GitHub presence, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 31
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 31.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 40.7
    discoverability: 80.0
    operational_transparency: 4.8
  previous_composite: 31.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenderly/tenderly-2026-06-20T195106.png
security:
- kind: domain-security
  name: Tenderly Domain Security
  slug: tenderly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenderly
tags:
- Web3
- Blockchain
- Smart Contracts
- Ethereum
- EVM
- Debugging
- Simulation
- Developer Tools
website: https://tenderly.co
---
