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
    error_semantics: false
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
    pagination_ratio: na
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
  score: 22.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.sommelier.finance
  baseurl_source: declared
  description: Integration-specific datasets (Kelp, ether.fi).
  name: Sommelier Integrations API
  slug: sommelier-integrations-api
- baseURL: https://api.sommelier.finance
  baseurl_source: declared
  conformant_ops: 1
  description: Protocol-wide metrics such as total value locked.
  name: Sommelier Protocol API
  slug: sommelier-protocol-api
- baseURL: https://api.sommelier.finance
  baseurl_source: declared
  description: Daily and hourly performance snapshots of Sommelier vaults (cellars).
  name: Sommelier Vault Data API
  slug: sommelier-vault-data-api
artifact_total: 10
collections:
- collection_type: open
  name: Sommelier Finance Integrations API
  slug: open-sommelier-integrations-api
- collection_type: open
  name: Sommelier Finance Integrations Protocol API
  slug: open-sommelier-protocol-api
- collection_type: open
  name: Sommelier Finance Integrations Vault Data API
  slug: open-sommelier-vault-data-api
common:
- group: company
  title: ''
  type: Blog
  url: https://somm.finance/blog
- group: company
  title: ''
  type: Website
  url: https://www.somm.finance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sommelier.finance/
- group: auth
  href: https://artifacts.apis.io/sommelier/security/sommelier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sommelier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sommelier/authentication/sommelier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sommelier-authentication.yml
- group: design
  href: https://artifacts.apis.io/sommelier/conventions/sommelier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sommelier-conventions.yml
- group: design
  href: https://artifacts.apis.io/sommelier/data-model/sommelier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sommelier-data-model.yml
- group: design
  href: https://artifacts.apis.io/sommelier/conformance/sommelier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sommelier-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sommelier/mcp/sommelier-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sommelier-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sommelier/llms/sommelier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sommelier-llms.txt
- group: other
  href: https://artifacts.apis.io/sommelier/overlays/sommelier-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sommelier-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sommelier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Sommelier (rebranding to "Somm") is a decentralized asset-management and DeFi vault protocol whose smart-contract "cellars" run automated yield strategies on Ethereum. It publishes a public, read-only HTTP API that exposes on-chain vault performance data — daily and hourly snapshots (APY, TVL, share price, total assets), protocol-wide total value locked, per-cellar snapshots, and integration datasets for Kelp and ether.fi points and balances. All endpoints are unauthenticated GET requests with path-based parameters and a { "Response": ... } envelope; the API currently serves the ethereum network. Backed by Multicoin Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sommelier.png
layout: provider
modified: '2026-10-06'
name: Sommelier
nav: Providers
network: true
overview: 'Sommelier is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Integrations API, Protocol API, and Vault Data API. Tagged areas include Company, Web3, DeFi, Blockchain, and Ethereum.


  The Sommelier catalog on APIs.io includes 1 Spectral governance ruleset.


  Sommelier''s developer surface includes engineering blog, authentication, and 10 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Sommelier API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sommelier-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 41.3
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 30.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sommelier/sommelier-2026-09-02T160153.png
security:
- kind: authentication
  name: Sommelier Authentication
  slug: sommelier-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Sommelier Domain Security
  slug: sommelier-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: Track Sommelier vault performance
  slug: sommelier-vault-performance
  url: https://artifacts.apis.io/sommelier/skills/sommelier-vault-performance.md
slug: sommelier
tags:
- Company
- Web3
- DeFi
- Blockchain
- Ethereum
- Vault
- Yield
- Analytics
- Cryptocurrency
website: https://www.somm.finance
---
