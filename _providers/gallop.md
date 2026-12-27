---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Gallop Agentic Access
  operation_count: 69
  slug: gallop-agentic-access
  summary_line: 69 operations · 15 acting
api_count: 3
apis:
- baseURL: https://api.prod.gallop.run/v1
  baseurl_source: declared
  description: The Ethereum API from Gallop — 28 operation(s) for ethereum.
  name: Gallop Ethereum API
  slug: gallop-ethereum-api
- baseURL: https://api.prod.gallop.run/v1
  baseurl_source: declared
  description: The Polygon API from Gallop — 21 operation(s) for polygon.
  name: Gallop Polygon API
  slug: gallop-polygon-api
- baseURL: https://api.prod.gallop.run/v1
  baseurl_source: declared
  description: The Solana API from Gallop — 18 operation(s) for solana.
  name: Gallop Solana API
  slug: gallop-solana-api
- baseURL: https://api.prod.gallop.run/v1
  baseurl_source: declared
  description: The Starknet API from Gallop — 2 operation(s) for starknet.
  name: Gallop Starknet API
  slug: gallop-starknet-api
artifact_total: 16
collections:
- collection_type: open
  name: Analytics Ethereum API
  slug: open-gallop-ethereum-api
- collection_type: open
  name: Analytics Ethereum Polygon API
  slug: open-gallop-polygon-api
- collection_type: open
  name: Analytics Ethereum Solana API
  slug: open-gallop-solana-api
- collection_type: open
  name: Analytics Ethereum Starknet API
  slug: open-gallop-starknet-api
common:
- group: other
  href: https://artifacts.apis.io/gallop/overlays/gallop-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gallop-analytics-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://higallop.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gallop.readme.io
- group: docs
  title: ''
  type: Documentation
  url: https://gallop.readme.io
- group: docs
  title: ''
  type: APIReference
  url: https://gallop.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://gallop.readme.io/docs/api-quick-start
- group: start
  title: ''
  type: SignUp
  url: https://higallop.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://higallop.com/terms/
- group: operate
  title: ''
  type: Support
  url: mailto:support@higallop.com
- group: agent
  href: https://artifacts.apis.io/gallop/llms/gallop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gallop-llms.txt
- group: auth
  href: https://artifacts.apis.io/gallop/authentication/gallop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gallop-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gallop/agentic-access/gallop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gallop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gallop/security/gallop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gallop-domain-security.yml
- group: design
  href: https://artifacts.apis.io/gallop/conventions/gallop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gallop-conventions.yml
- group: design
  href: https://artifacts.apis.io/gallop/errors/gallop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gallop-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/gallop/rate-limits/gallop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gallop-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gallop/data-model/gallop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gallop-data-model.yml
- group: design
  href: https://artifacts.apis.io/gallop/lifecycle/gallop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gallop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gallop/conformance/gallop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gallop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gallop/mcp/gallop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gallop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gallop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Gallop is an NFT data and analytics platform (backed by Amplify Partners) that provides composable data-aggregation, analytics and insight APIs so data engineers, developers and data scientists can rapidly deploy NFT products and experiences. Its REST APIs cover Ethereum, Solana, Polygon and Starknet across three surfaces: a Data API (collections, tokens, traits, transactions, wallet holdings, live listings, floor prices, ENS lookup), an Analytics API (collection/token summaries, rarity, wash-trade detection, OHLC candlesticks, leaderboards, wallet P&L) and an Insights API (token appraisal/liquidation estimates, wallet activity labels and wallet valuation). Authentication is via an x-api-key header, all operations are POST, and calls are limited to 5 requests/second. Note: as of mid-2026 the primary domain (higallop.com) is in registry redemption and the api.prod.gallop.run backend is unreachable, though the developer documentation remains published on ReadMe.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gallop.png
layout: provider
modified: '2026-07-19'
name: Gallop
nav: Providers
network: true
overview: 'Gallop publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ethereum API, Polygon API, Solana API, and 1 more. Tagged areas include Company, Developer Tools, NFT, Blockchain, and Web3.


  The Gallop catalog on APIs.io includes 1 Spectral governance ruleset.


  Gallop''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, and 15 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: Gallop Rate Limits
  slug: gallop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Gallop API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: gallop-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 43.6
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gallop/gallop-2026-07-25T215406.png
security:
- kind: authentication
  name: Gallop Authentication
  slug: gallop-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gallop Domain Security
  slug: gallop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Gallop collection market snapshot
  slug: gallop-collection-market-snapshot
  url: https://artifacts.apis.io/gallop/skills/gallop-collection-market-snapshot.md
- name: Gallop token rarity and appraisal
  slug: gallop-token-rarity-and-appraisal
  url: https://artifacts.apis.io/gallop/skills/gallop-token-rarity-and-appraisal.md
- name: Gallop wallet portfolio valuation
  slug: gallop-wallet-portfolio-valuation
  url: https://artifacts.apis.io/gallop/skills/gallop-wallet-portfolio-valuation.md
slug: gallop
tags:
- Company
- Developer Tools
- NFT
- Blockchain
- Web3
- Data
- Analytics
- Cryptocurrency
- Ethereum
- Solana
website: https://higallop.com
---
