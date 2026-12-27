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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Babylon Labs Agentic Access
  operation_count: 19
  slug: babylon-labs-agentic-access
  summary_line: 19 operations · 1 acting
api_count: 1
apis:
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: Shared API endpoints
  name: Babylon Labs Shared API
  slug: babylon-labs-shared-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Apr API from Babylon Labs — 1 operation(s) for apr.
  name: Babylon Labs Apr API
  slug: babylon-labs-apr-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Delegation API from Babylon Labs — 2 operation(s) for delegation.
  name: Babylon Labs Delegation API
  slug: babylon-labs-delegation-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Delegations API from Babylon Labs — 1 operation(s) for delegations.
  name: Babylon Labs Delegations API
  slug: babylon-labs-delegations-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Finality Providers API from Babylon Labs — 2 operation(s) for finality providers.
  name: Babylon Labs Finality Providers API
  slug: babylon-labs-finality-providers-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Global Params API from Babylon Labs — 1 operation(s) for global params.
  name: Babylon Labs Global Params API
  slug: babylon-labs-global-params-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Network Info API from Babylon Labs — 1 operation(s) for network info.
  name: Babylon Labs Network Info API
  slug: babylon-labs-network-info-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Prices API from Babylon Labs — 1 operation(s) for prices.
  name: Babylon Labs Prices API
  slug: babylon-labs-prices-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Staker API from Babylon Labs — 2 operation(s) for staker.
  name: Babylon Labs Staker API
  slug: babylon-labs-staker-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Stats API from Babylon Labs — 3 operation(s) for stats.
  name: Babylon Labs Stats API
  slug: babylon-labs-stats-api
- baseURL: https://staking-api.babylonlabs.io
  baseurl_source: declared
  description: The Unbonding API from Babylon Labs — 2 operation(s) for unbonding.
  name: Babylon Labs Unbonding API
  slug: babylon-labs-unbonding-api
artifact_total: 18
collections:
- collection_type: open
  name: Babylon Staking shared API
  slug: open-babylon-labs-shared-api
- collection_type: open
  name: Babylon Staking shared v1 API
  slug: open-babylon-labs-v1-api
- collection_type: open
  name: Babylon Staking shared v2 API
  slug: open-babylon-labs-v2-api
common:
- group: agent
  href: https://artifacts.apis.io/babylon-labs/agentic-access/babylon-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/babylon-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/babylon-labs/security/babylon-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babylon-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/babylon-labs/llms/babylon-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/babylon-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/babylon-labs/packages/babylon-labs-packages.yml
  title: ''
  type: Packages
  url: packages/babylon-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/babylon-labs/packages/babylon-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/babylon-labs-packages.yml
- group: design
  href: https://artifacts.apis.io/babylon-labs/errors/babylon-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/babylon-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/babylon-labs/conventions/babylon-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/babylon-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/babylon-labs/lifecycle/babylon-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/babylon-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/babylon-labs/lifecycle/babylon-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/babylon-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/babylon-labs/conformance/babylon-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/babylon-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/babylon-labs/data-model/babylon-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/babylon-labs-data-model.yml
- group: agent
  href: https://artifacts.apis.io/babylon-labs/mcp/babylon-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/babylon-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/babylon-labs/overlays/babylon-labs-staking-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/babylon-labs-staking-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/babylon-labs/changelog/babylon-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/babylon-labs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/babylon-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.babylonlabs.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.babylonlabs.io/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.babylonlabs.io/stakers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/babylonlabs-io
- group: company
  title: ''
  type: Blog
  url: https://babylonlabs.io/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/babylonglobal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://babylonlabs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://babylonlabs.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://babylonlabs.io
- group: commercial
  href: https://artifacts.apis.io/babylon-labs/terms/babylon-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/babylon-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/babylon-labs/privacy/babylon-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babylon-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/babylon-labs/eligibility/babylon-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/babylon-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/babylon-labs/ai-preferences/babylon-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/babylon-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/babylon-labs/data-license/babylon-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/babylon-labs-data-license.yml
created: '2026-07-17'
description: Babylon Labs builds the Bitcoin staking protocol that lets BTC holders secure Proof-of-Stake networks without custody, bridges, or wrapping. BTC is locked in time-locked covenant scripts on Bitcoin L1 and delegated to finality providers, providing Bitcoin-grade economic security to Cosmos chains, rollups, and other Bitcoin Supercharged Networks (BSNs) while stakers retain self-custody. Its mainnet, Babylon Genesis, launched April 2025 on CometBFT with CosmWasm smart contracts and the BABY native token. Babylon exposes a public Babylon Staking API for querying delegations, finality providers, network parameters, stats, prices, and APR, plus Go and TypeScript SDKs, node/operator daemons, and CosmWasm contracts.
image: https://avatars.githubusercontent.com/u/175623330?v=4
layout: provider
modified: '2026-07-18'
name: Babylon Labs
nav: Providers
network: true
overview: 'Babylon Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Shared API, Apr API, Delegation API, and 8 more. Tagged areas include Company, Crypto Defi, Bitcoin, Bitcoin Staking, and Blockchain.


  The Babylon Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Babylon Labs'' developer surface includes changelog, documentation, getting-started guide, engineering blog, support, and 24 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Babylon Labs API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: babylon-labs-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 58.6
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/babylon-labs/babylon-labs-2026-07-25T202203.png
security:
- kind: domain-security
  name: Babylon Labs Domain Security
  slug: babylon-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Check Babylon BTC staking status
  slug: babylon-labs-check-staking-status
  url: https://artifacts.apis.io/babylon-labs/skills/babylon-labs-check-staking-status.md
slug: babylon-labs
tags:
- Company
- Crypto Defi
- Bitcoin
- Bitcoin Staking
- Blockchain
- Cosmos
- Proof of Stake
- DeFi
- Staking
website: https://babylonlabs.io
---
