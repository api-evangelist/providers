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
api_count: 1
apis:
- description: Public GraphQL Subgraph API (served via The Graph) for querying Superfluid protocol state — streams/flows, distribution pools, accounts, SuperTokens, token statistics, and events — across supported EV
  name: Superfluid Subgraph API
  slug: superfluid-subgraph-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.superfluid.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superfluid.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superfluid.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.superfluid.org/docs/technical-reference/Architecture
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superfluid.org/docs/sdk/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superfluid-finance
- group: company
  title: ''
  type: Blog
  url: https://superfluid.org/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/pPzPEDMVua
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superfluid.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superfluidorg.notion.site/Privacy-Policy-3574b6e22ae980b7ada5c70bab11719c
- group: build
  href: https://artifacts.apis.io/superfluid/packages/superfluid-packages.yml
  title: ''
  type: SDKs
  url: packages/superfluid-packages.yml
- group: build
  href: https://artifacts.apis.io/superfluid/packages/superfluid-packages.yml
  title: ''
  type: Packages
  url: packages/superfluid-packages.yml
- group: design
  href: https://artifacts.apis.io/superfluid/components/superfluid-components.yml
  title: ''
  type: Components
  url: components/superfluid-components.yml
- group: agent
  href: https://artifacts.apis.io/superfluid/well-known/superfluid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superfluid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/superfluid/llms/superfluid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superfluid-llms.txt
- group: auth
  href: https://artifacts.apis.io/superfluid/security/superfluid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superfluid-domain-security.yml
- group: other
  title: ''
  type: Explorer
  url: https://explorer.superfluid.org
- group: commercial
  href: https://artifacts.apis.io/superfluid/terms/superfluid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superfluid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superfluid/eligibility/superfluid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superfluid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superfluid/ai-preferences/superfluid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superfluid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superfluid/data-license/superfluid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superfluid-data-license.yml
created: '2026-07-17'
description: Superfluid is a money-streaming protocol for real-time, on-chain cashflows, enabling continuous "payments by the second" to any wallet address across EVM networks. Built by Superfluid Labs, the protocol powers salaries, subscriptions, rewards, airdrops, vesting, and incentive distributions as programmable token streams and distribution pools. Developers integrate via first-party TypeScript SDKs (@superfluid-finance/sdk-core, sdk-redux), the on-chain smart contracts (@superfluid-finance/ethereum-contracts), an embeddable checkout Widget, and a public GraphQL Subgraph API served through The Graph for querying streams, pools, accounts, and token statistics. The protocol has streamed over $1.6B to 1.27M recipients across DeFi, SocialFi, and gaming use cases.
image: https://raw.githubusercontent.com/api-evangelist/superfluid/refs/heads/main/apis.yml
layout: provider
modified: '2026-07-21'
name: Superfluid
nav: Providers
network: true
overview: 'Superfluid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, DeFi, and Payments.


  Superfluid''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 16 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superfluid/superfluid-2026-09-02T161227.png
security:
- kind: domain-security
  name: Superfluid Domain Security
  slug: superfluid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superfluid
tags:
- Company
- Web3
- Blockchain
- DeFi
- Payments
- Money Streaming
- Ethereum
- GraphQL
- Smart Contracts
- Cryptocurrency
website: https://www.superfluid.org
---
