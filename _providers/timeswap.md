---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
- baseURL: https://api.timeswap.io
  baseurl_source: declared
  description: The FastAPI API from Timeswap — 1 operation(s) for fastapi.
  name: Timeswap FastAPI API
  slug: timeswap-fastapi-api
- baseURL: https://api.timeswap.io
  baseurl_source: declared
  description: The Paulygon API from Timeswap — 1 operation(s) for paulygon.
  name: Timeswap Paulygon API
  slug: timeswap-paulygon-api
- baseURL: https://api.timeswap.io
  baseurl_source: declared
  description: The Pools API from Timeswap — 10 operation(s) for pools.
  name: Timeswap Pools API
  slug: timeswap-pools-api
- baseURL: https://api.timeswap.io
  baseurl_source: declared
  description: The TaskON API from Timeswap — 1 operation(s) for taskon.
  name: Timeswap TaskON API
  slug: timeswap-taskon-api
- baseURL: https://api.timeswap.io
  baseurl_source: declared
  description: The Token API from Timeswap — 1 operation(s) for token.
  name: Timeswap Token API
  slug: timeswap-token-api
artifact_total: 14
collections:
- collection_type: open
  name: Fast FastAPI API
  slug: open-timeswap-fastapi-api
- collection_type: open
  name: Fast FastAPI Paulygon API
  slug: open-timeswap-paulygon-api
- collection_type: open
  name: Fast FastAPI Pools API
  slug: open-timeswap-pools-api
- collection_type: open
  name: Fast FastAPI TaskON API
  slug: open-timeswap-taskon-api
- collection_type: open
  name: Fast FastAPI Token API
  slug: open-timeswap-token-api
common:
- group: company
  title: ''
  type: Blog
  url: https://timeswap.io/blog/
- group: other
  href: https://artifacts.apis.io/timeswap/overlays/timeswap-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/timeswap-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/timeswap/security/timeswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timeswap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timeswap.io
- group: docs
  title: ''
  type: Documentation
  url: https://timeswap.gitbook.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Timeswap-Labs
- group: company
  title: ''
  type: Blog
  url: https://timeswap.medium.com/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/timeswap
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TimeswapLabs
- group: other
  title: ''
  type: Telegram
  url: https://t.me/timeswap
- group: other
  title: ''
  type: Whitepaper
  url: https://timeswap.io/whitepaper.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timeswap.io/terms/
- group: build
  href: https://artifacts.apis.io/timeswap/packages/timeswap-packages.yml
  title: ''
  type: Packages
  url: packages/timeswap-packages.yml
- group: build
  href: https://artifacts.apis.io/timeswap/packages/timeswap-packages.yml
  title: ''
  type: SDKs
  url: packages/timeswap-packages.yml
- group: agent
  href: https://artifacts.apis.io/timeswap/well-known/timeswap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timeswap-well-known.yml
- group: agent
  href: https://artifacts.apis.io/timeswap/mcp/timeswap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/timeswap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/timeswap/llms/timeswap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timeswap-llms.txt
- group: design
  href: https://artifacts.apis.io/timeswap/conformance/timeswap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timeswap-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://timeswap.gitbook.io/docs/audits
- group: design
  href: https://artifacts.apis.io/timeswap/errors/timeswap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timeswap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/timeswap/lifecycle/timeswap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/timeswap-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/timeswap/authentication/timeswap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timeswap-authentication.yml
- group: design
  href: https://artifacts.apis.io/timeswap/conventions/timeswap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/timeswap-conventions.yml
- group: design
  href: https://artifacts.apis.io/timeswap/data-model/timeswap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timeswap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/timeswap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/timeswap/terms/timeswap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timeswap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/timeswap/compliance/timeswap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/timeswap-compliance.yml
- group: other
  href: https://artifacts.apis.io/timeswap/eligibility/timeswap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/timeswap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/timeswap/ai-preferences/timeswap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/timeswap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/timeswap/data-license/timeswap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/timeswap-data-license.yml
created: '2026-07-17'
description: Timeswap is a decentralized fixed-maturity lending and borrowing protocol built by Timeswap Labs. Its AMM lets lenders earn fixed interest, borrowers take non-liquidatable loans against any ERC-20 collateral, and liquidity providers act as the counterparty, across pools on multiple EVM chains. Alongside the on-chain V2 contracts, Timeswap runs a public backend API at api.timeswap.io serving pools, caps, tokens, and spot prices to its dApp, and publishes TypeScript SDK packages under the @timeswap-labs npm scope.
image: https://avatars.githubusercontent.com/u/75018723?v=4
layout: provider
modified: '2026-10-06'
name: Timeswap
nav: Providers
network: true
overview: 'Timeswap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including FastAPI API, Paulygon API, Pools API, and 2 more. Tagged areas include Company, Web3, DeFi, Lending, and Borrowing.


  The Timeswap catalog on APIs.io includes 1 Spectral governance ruleset.


  Timeswap''s developer surface includes engineering blog, documentation, support, authentication, and 26 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Timeswap API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: timeswap-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.29
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 37.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/timeswap/timeswap-2026-09-02T163804.png
security:
- kind: authentication
  name: Timeswap Authentication
  slug: timeswap-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Timeswap Domain Security
  slug: timeswap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Query Timeswap pools and token prices
  slug: timeswap-query-pools-and-prices
  url: https://artifacts.apis.io/timeswap/skills/timeswap-query-pools-and-prices.md
slug: timeswap
tags:
- Company
- Web3
- DeFi
- Lending
- Borrowing
- Liquidity Pools
- Fixed Income
- Blockchain
- Cryptocurrency
website: https://timeswap.io
---
