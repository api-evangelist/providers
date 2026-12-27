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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Parafi Agentic Access
  operation_count: 23
  slug: parafi-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://parafi.tech/api
  baseurl_source: declared
  conformant_ops: 1
  description: Avalanche validator and network supply endpoints.
  name: Parafi Avalanche API
  slug: parafi-avalanche-api
- baseURL: https://parafi.tech/api
  baseurl_source: declared
  conformant_ops: 1
  description: Ethereum network and sidecar metrics.
  name: Parafi Ethereum API
  slug: parafi-ethereum-api
- baseURL: https://parafi.tech/api
  baseurl_source: declared
  conformant_ops: 0
  description: Token price endpoints for supported assets.
  name: Parafi Market API
  slug: parafi-market-api
- baseURL: https://parafi.tech/api
  baseurl_source: declared
  conformant_ops: 7
  description: ParaFi validator, rewards, stake, and Solana network endpoints.
  name: Parafi Solana API
  slug: parafi-solana-api
artifact_total: 13
collections:
- collection_type: open
  name: ParaFi Tech Avalanche API
  slug: open-parafi-avalanche-api
- collection_type: open
  name: ParaFi Tech Avalanche Ethereum API
  slug: open-parafi-ethereum-api
- collection_type: open
  name: ParaFi Tech Avalanche Market API
  slug: open-parafi-market-api
- collection_type: open
  name: ParaFi Tech Avalanche Solana API
  slug: open-parafi-solana-api
common:
- group: other
  href: https://artifacts.apis.io/parafi/overlays/parafi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parafi-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parafi.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://parafi.tech/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://parafi.tech/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://parafi.tech/solana/integration-guide
- group: operate
  title: ''
  type: Support
  url: mailto:info@parafi.tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parafi.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parafi.tech/privacy
- group: auth
  href: https://artifacts.apis.io/parafi/authentication/parafi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parafi-authentication.yml
- group: design
  href: https://artifacts.apis.io/parafi/conventions/parafi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parafi-conventions.yml
- group: design
  href: https://artifacts.apis.io/parafi/errors/parafi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parafi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parafi/lifecycle/parafi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parafi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parafi/conformance/parafi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parafi-conformance.yml
- group: design
  href: https://artifacts.apis.io/parafi/data-model/parafi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parafi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/parafi/mcp/parafi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parafi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parafi/llms/parafi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parafi-llms.txt
- group: agent
  href: https://artifacts.apis.io/parafi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/parafi/agentic-access/parafi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parafi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parafi/security/parafi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parafi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parafi.com/
- group: company
  title: ''
  type: Blog
  url: https://parafi.com/library
- group: commercial
  href: https://artifacts.apis.io/parafi/terms/parafi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parafi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parafi/privacy/parafi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parafi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parafi/eligibility/parafi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parafi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/parafi/data-license/parafi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parafi-data-license.yml
created: '2026-07-17'
description: ParaFi is a blockchain and digital-asset investment firm (ParaFi Capital) whose technology division, ParaFi Tech (parafi.tech), operates staking validators across Solana, Ethereum, Avalanche, and Aptos and publishes a free, public, read-only REST API for on-chain staking and network data. The ParaFi Tech API (OpenAPI 3.0.3, 23 GET operations, no authentication) serves validator APY/APR and MEV contribution, Solana delegator rewards by staker/validator/epoch, active-stake and delegator breakdowns, real-time and historical network health (TPS, block time, compute units, leader slots), Ethereum and Avalanche network stats, and CoinGecko-backed token prices. It is explicitly designed for dashboards, AI agents, and programmatic integrations, shipping llms.txt, an extended llms-full.txt, and a skill.md agent guide alongside the OpenAPI.
image: https://parafi.tech/favicon.ico
layout: provider
modified: '2026-07-20'
name: Parafi
nav: Providers
network: true
overview: 'Parafi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Avalanche API, Ethereum API, Market API, and 1 more. Tagged areas include Company, Fintech, Blockchain, Digital Assets, and Staking.


  The Parafi catalog on APIs.io includes 1 Spectral governance ruleset.


  Parafi''s developer surface includes documentation, API reference, getting-started guide, support, authentication, engineering blog, and 19 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Parafi API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: parafi-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 45.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.84
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 18.2
    contract_quality: 43.1
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/parafi/parafi-2026-08-07T191404.png
security:
- kind: authentication
  name: Parafi Authentication
  slug: parafi-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Parafi Domain Security
  slug: parafi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: parafi-tech
  slug: parafi-tech
  url: https://artifacts.apis.io/parafi/skills/parafi-tech.md
slug: parafi
tags:
- Company
- Fintech
- Blockchain
- Digital Assets
- Staking
- Validator
- Solana
- Ethereum
- Avalanche
- DeFi
- Market Data
website: https://parafi.com/
---
