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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vault-content-api.teahouse.finance
  baseurl_source: declared
  description: Share transaction logs
  name: Teahouse Finance Logs API
  slug: teahouse-logs-api
- baseURL: https://vault-content-api.teahouse.finance
  baseurl_source: declared
  description: Vault performance time series
  name: Teahouse Finance Performance API
  slug: teahouse-performance-api
- baseURL: https://vault-content-api.teahouse.finance
  baseurl_source: declared
  conformant_ops: 0
  description: Vault catalog and metadata
  name: Teahouse Finance Vaults API
  slug: teahouse-vaults-api
artifact_total: 10
collections:
- collection_type: open
  name: Teahouse Vault Logs API
  slug: open-teahouse-logs-api
- collection_type: open
  name: Teahouse Vault Logs Performance API
  slug: open-teahouse-performance-api
- collection_type: open
  name: Teahouse Vault Logs Vaults API
  slug: open-teahouse-vaults-api
common:
- group: other
  href: https://artifacts.apis.io/teahouse/overlays/teahouse-vault-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teahouse-vault-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/teahouse/security/teahouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teahouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teahouse.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.teahouse.finance/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teahouse.finance/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.teahouse.finance/docs/vault-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.teahouse.finance/docs/for-developers/vault-api-introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TeahouseFinance
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@teahouse.finance
- group: operate
  title: ''
  type: Support
  url: https://docs.teahouse.finance/docs/other-information/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://vault.teahouse.finance/
- group: auth
  href: https://artifacts.apis.io/teahouse/authentication/teahouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teahouse-authentication.yml
- group: design
  href: https://artifacts.apis.io/teahouse/errors/teahouse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teahouse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teahouse/conventions/teahouse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teahouse-conventions.yml
- group: design
  href: https://artifacts.apis.io/teahouse/data-model/teahouse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teahouse-data-model.yml
- group: design
  href: https://artifacts.apis.io/teahouse/lifecycle/teahouse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teahouse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teahouse/conformance/teahouse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teahouse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teahouse/mcp/teahouse-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/teahouse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teahouse/llms/teahouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teahouse-llms.txt
- group: agent
  href: https://artifacts.apis.io/teahouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Teahouse Finance, founded in 2021, is a multi-strategy DeFi asset-management platform that sits as a simplified layer above protocols such as Uniswap V3, removing the complexity of managing liquidity and crypto assets. It runs audited smart-contract vaults across multiple chains — LP Vaults, Portfolio Vaults, the Easy-Earn delta-neutral strategy, and Tea-REX — for both individual and enterprise clients. Teahouse exposes a public read-only Vault API (HTTP/JSON) over its permissionless vaults: the vault catalog, per-vault performance time series (TVL, fee APR, share-token APR, share price), and account/vault share transaction logs. Vaults are of type V3Pair (a single Uniswap V3 LP pair) or V3Port (a portfolio of multiple positions). Surfaced as a portfolio company of Pantera Capital and enriched into the API Evangelist network from its published developer documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teahouse.png
layout: provider
modified: '2026-07-21'
name: Teahouse Finance
nav: Providers
network: true
overview: 'Teahouse Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Logs API, Performance API, and Vaults API. Tagged areas include Company, Cryptocurrency, DeFi, Blockchain, and Vault.


  The Teahouse Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Teahouse Finance''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 13 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Teahouse Finance API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: teahouse-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 36.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/teahouse/teahouse-2026-09-02T162648.png
security:
- kind: authentication
  name: Teahouse Finance Authentication
  slug: teahouse-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Teahouse Finance Domain Security
  slug: teahouse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Monitor Teahouse vault performance and flows
  slug: teahouse-vault-monitoring
  url: https://artifacts.apis.io/teahouse/skills/teahouse-vault-monitoring.md
slug: teahouse
tags:
- Company
- Cryptocurrency
- DeFi
- Blockchain
- Vault
- Liquidity Management
- Asset Management
- Uniswap
- Web3
website: https://teahouse.finance/
---
