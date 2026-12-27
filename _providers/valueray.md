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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ValueRay Agentic Access
  operation_count: 1
  slug: valueray-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.valueray.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Aggregated technical, quantitative, and sentiment data for a single symbol.
  name: ValueRay Symbol Data API
  slug: valueray-symbol-data-api
artifact_total: 16
collections:
- collection_type: open
  name: ValueRay Symbol Data API
  slug: open-valueray-symbol-data-api
- collection_type: open
  name: ValueRay Symbol Data API
  slug: open-valueray-symbol-data
common:
- group: agent
  href: https://artifacts.apis.io/valueray/agentic-access/valueray-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valueray-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/valueray/security/valueray-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/valueray-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/valueray/security/valueray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valueray-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.valueray.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://www.valueray.com/api
- group: other
  title: Field Definitions and Scoring Logic
  type: FieldDefinitions
  url: https://www.valueray.com/prompts/_explanations.md
- group: other
  title: Stocks and ETFs Screener Presets
  type: Screener
  url: https://www.valueray.com/presets/long-setups
- group: commercial
  href: https://artifacts.apis.io/valueray/plans/valueray-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/valueray-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valueray/rate-limits/valueray-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/valueray-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/valueray/finops/valueray-finops.yml
  title: FinOps
  type: FinOps
  url: finops/valueray-finops.yml
- group: design
  href: https://artifacts.apis.io/valueray/vocabulary/valueray-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/valueray-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/valueray/json-ld/valueray-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/valueray-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://www.valueray.com/llms.txt
created: '2026-05-06'
description: AI-ready financial data API for stocks and ETFs. ValueRay aggregates technical, quantitative, and sentiment data with risk metrics, peer percentiles, and market regime signals into AI/LLM-friendly responses optimized for agents that need explainable financial overviews of specific symbols.
examples:
- key_count: 2
  name: ValueRay Getsymboldata Example
  slug: valueray-getSymbolData-example
finops:
- has_sources: true
  method: generated
  name: ValueRay Finops
  primary_unit: ''
  service_category: Market Data
  slug: valueray-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valueray.png
json_schemas:
- name: ValueRay Symbol Data
  property_count: 23
  slug: valueray-symbol-data
json_structures:
- name: ValueRay Symbol Data Structure
  property_count: 0
  slug: valueray-symbol-data-structure
jsonld:
- class_count: 76
  name: Valueray Context
  property_count: 1
  slug: valueray-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.valueray.com over HTTP; 5 tools listed.
  name: ValueRay MCP Server
  slug: valueray
modified: '2026-05-19'
name: ValueRay
nav: Providers
network: true
overview: 'ValueRay publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Symbol Data API. Tagged areas include AI/LLM, ETFs, Financial Data, Quantitative, and Stocks.


  The ValueRay catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ValueRay''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: ValueRay Plans Pricing
  plan_count: 2
  slug: valueray-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: ValueRay Rate Limits
  slug: valueray-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ValueRay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: valueray-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: ValueRay API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 2
  slug: valueray-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 20.6
      score: 23.3
      weight: 0.15
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 60.6
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/valueray/valueray-2026-06-20T200802.png
security:
- kind: domain-security
  name: ValueRay Domain Security
  slug: valueray-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ValueRay Vulnerability Disclosure
  slug: valueray-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: valueray
tags:
- AI/LLM
- ETFs
- Financial Data
- Quantitative
- Stocks
- Technical Analysis
website: https://www.valueray.com/
---
