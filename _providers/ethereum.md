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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ethereum Agentic Access
  operation_count: 1
  slug: ethereum-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: http://localhost:8545
  baseurl_source: spec
  description: The Ethereum JSON RPC API API from Ethereum — 1 operation(s) for ethereum json rpc api.
  name: Ethereum JSON RPC API
  slug: ethereum-ethereum-json-rpc-api-api
artifact_total: 13
collections:
- collection_type: open
  name: Ethereum JSON-RPC Ethereum JSON RPC API API
  slug: open-ethereum-ethereum-json-rpc-api-api
- collection_type: open
  name: Ethereum JSON-RPC API
  slug: open-ethereum-json-rpc
common:
- group: commercial
  href: https://artifacts.apis.io/ethereum/plans/ethereum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethereum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ethereum/rate-limits/ethereum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ethereum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ethereum/finops/ethereum-finops.yml
  title: ''
  type: FinOps
  url: finops/ethereum-finops.yml
- group: agent
  href: https://artifacts.apis.io/ethereum/agentic-access/ethereum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ethereum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ethereum/security/ethereum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ethereum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ethereum/security/ethereum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethereum-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ethereum-foundation
- group: docs
  href: https://artifacts.apis.io/ethereum/json-schema/ethereum-json-rpc-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ethereum-json-rpc-schema.json
- group: design
  href: https://artifacts.apis.io/ethereum/json-ld/ethereum-json-rpc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ethereum-json-rpc-context.jsonld
- group: company
  title: ''
  type: Website
  url: https://ethereum.org
- group: docs
  title: ''
  type: Documentation
  url: https://ethereum.org/en/developers/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ethereum.org/en/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ethereum
- group: build
  title: ''
  type: Integrations
  url: https://ethereum.org/apps
- group: agent
  title: ''
  type: LlmsText
  url: https://ethereum.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.ethereum.org/feed.xml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/ethereum/remote-signing-api/blob/44e9e0dcc115c91f8b739684f4789a8310476bd9/.spectral.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ethereum/zk-skills
created: '2025-01-01'
description: Ethereum is a decentralized, open-source blockchain platform that supports smart contracts - self-executing programs that run on its distributed network. It is the foundation for a vast ecosystem of decentralized applications (dApps), tokens, DeFi protocols, and NFTs, and uses a proof-of-stake consensus mechanism.
finops:
- has_sources: false
  method: generated
  name: Ethereum Finops
  primary_unit: request
  service_category: API
  slug: ethereum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ethereum.png
json_schemas:
- name: Ethereum Data Models
  property_count: 0
  slug: ethereum-json-rpc
jsonld:
- class_count: 0
  name: Ethereum Json Rpc Context
  property_count: 8
  slug: ethereum-json-rpc-context
layout: provider
modified: '2026-09-16'
name: Ethereum
nav: Providers
network: true
overview: 'Ethereum publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: JSON RPC API. Tagged areas include Blockchain, DeFi, Ethereum, JSON-RPC, and Smart Contracts.


  The Ethereum catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ethereum''s developer surface includes documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Ethereum Plans Pricing
  plan_count: 3
  slug: ethereum-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Ethereum Rate Limits
  slug: ethereum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Ethereum — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: ethereum-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Ethereum — remote signing api rules
  rule_count: 3
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: ethereum-remote-signing-api-spectral-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 18.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 54.5
    contract_quality: 17.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ethereum/ethereum-2026-06-20T180835.png
security:
- kind: domain-security
  name: Ethereum Domain Security
  slug: ethereum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ethereum Vulnerability Disclosure
  slug: ethereum-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ethereum
tags:
- Blockchain
- DeFi
- Ethereum
- JSON-RPC
- Smart Contracts
- Web3
website: https://ethereum.org
---
