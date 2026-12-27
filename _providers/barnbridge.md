---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BarnBridge Agentic Access
  operation_count: 48
  slug: barnbridge-agentic-access
  summary_line: 48 operations
api_count: 1
apis:
- baseURL: https://api-v2.barnbridge.com
  baseurl_source: declared
  description: BarnBridge DAO proposals, voting, and treasury
  name: BarnBridge Governance API
  slug: barnbridge-governance-api
- baseURL: https://api-v2.barnbridge.com
  baseurl_source: declared
  description: Price-volatility pools with upside exposure and downside protection
  name: BarnBridge SMART Alpha API
  slug: barnbridge-smart-alpha-api
- baseURL: https://api-v2.barnbridge.com
  baseurl_source: declared
  description: Automated token-ratio rebalancing tranches
  name: BarnBridge SMART Exposure API
  slug: barnbridge-smart-exposure-api
- baseURL: https://api-v2.barnbridge.com
  baseurl_source: declared
  description: Structured-product yield pools with senior/junior tranches
  name: BarnBridge SMART Yield API
  slug: barnbridge-smart-yield-api
- baseURL: https://api-v2.barnbridge.com
  baseurl_source: declared
  description: Staking-actions analytics and charts
  name: BarnBridge Yield Farming API
  slug: barnbridge-yield-farming-api
artifact_total: 20
collections:
- collection_type: open
  name: BarnBridge Governance API
  slug: open-barnbridge-governance-api
- collection_type: open
  name: BarnBridge Governance SMART Alpha API
  slug: open-barnbridge-smart-alpha-api
- collection_type: open
  name: BarnBridge Governance SMART Exposure API
  slug: open-barnbridge-smart-exposure-api
- collection_type: open
  name: BarnBridge Governance SMART Yield API
  slug: open-barnbridge-smart-yield-api
- collection_type: open
  name: BarnBridge Governance Yield Farming API
  slug: open-barnbridge-yield-farming-api
common:
- group: agent
  href: https://artifacts.apis.io/barnbridge/agentic-access/barnbridge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barnbridge-agentic-access.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/json-ld/context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/json-schema/smart-yield-pool.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/json-schema/governance-proposal.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/json-schema/smart-alpha-pool.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/json-schema/smart-exposure-tranche.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BarnBridge
- group: company
  title: ''
  type: Website
  url: https://barnbridge.com
- group: other
  title: ''
  type: Application
  url: https://app.barnbridge.com
- group: docs
  title: ''
  type: Documentation
  url: https://barnbridge.gitbook.io/docs
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/FfEhsVk
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/barn_bridge
- group: operate
  title: ''
  type: Forums
  url: https://forum.barnbridge.com
- group: other
  title: ''
  type: Whitepaper
  url: https://github.com/BarnBridge/BarnBridge-Whitepaper
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/barnbridge/refs/heads/main/finops/finops.yml
created: '2026-06-14'
description: BarnBridge is a risk tokenization DeFi protocol that allows users to hedge yield sensitivity and price volatility by transforming debt pools into structured products with varying risk and return characteristics. It offers SMART Yield bonds with junior and senior tranches, SMART Alpha for price volatility management, SMART Exposure for automated rebalancing, and yield farming analytics via a REST API.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barnbridge.png
json_schemas:
- name: GovernanceProposal
  property_count: 9
  slug: governance-proposal
- name: SmartAlphaPool
  property_count: 14
  slug: smart-alpha-pool
- name: SmartExposureTranche
  property_count: 11
  slug: smart-exposure-tranche
- name: SmartYieldPool
  property_count: 14
  slug: smart-yield-pool
jsonld:
- class_count: 87
  name: context Context
  property_count: 0
  slug: context
layout: provider
modified: '2026-06-14'
name: BarnBridge
nav: Providers
network: true
overview: 'BarnBridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Governance API, SMART Alpha API, SMART Exposure API, and 2 more. Tagged areas include DeFi, Risk Tokenization, Yield, Blockchain, and Ethereum.


  The BarnBridge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BarnBridge''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: BarnBridge — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: barnbridge-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 49.4
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/barnbridge/barnbridge-2026-06-20T173007.png
slug: barnbridge
tags:
- DeFi
- Risk Tokenization
- Yield
- Blockchain
- Ethereum
- SMART Yield
- Structured Products
- Tranches
website: https://barnbridge.com
---
