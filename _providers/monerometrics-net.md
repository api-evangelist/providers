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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: monerometrics-net Agentic Access
  operation_count: 29
  slug: monerometrics-net-agentic-access
  summary_line: 29 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Blocks by height or hash, and how each was attributed to a pool.
  name: monerometrics-net Chain API
  slug: monerometrics-net-chain-api
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Pool shares, and the pool APIs the attribution relies on.
  name: monerometrics-net Mining pools API
  slug: monerometrics-net-mining-pools-api
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Hashrate, block time, mempool, emission and fees.
  name: monerometrics-net Network API
  slug: monerometrics-net-network-api
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Centralized spot price against the Haveno peer-to-peer market.
  name: monerometrics-net Price and Haveno API
  slug: monerometrics-net-price-and-haveno-api
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Chain reorganizations and orphan blocks this node observed live.
  name: monerometrics-net Reorgs and orphans API
  slug: monerometrics-net-reorgs-and-orphans-api
- baseURL: https://api.monerometrics.net
  baseurl_source: declared
  description: Health of this API and of the index behind it.
  name: monerometrics-net Service API
  slug: monerometrics-net-service-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/monerometrics-net/capabilities/monerometrics-net-capability-edges.yml
  title: monerometrics-net Business Capability Map
  type: CapabilityMap
  url: capabilities/monerometrics-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/monerometrics-net/agentic-access/monerometrics-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monerometrics-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/monerometrics-net/rules/monerometrics-net-rules.yml
  title: ''
  type: Spectral
  url: rules/monerometrics-net-rules.yml
- group: design
  href: https://artifacts.apis.io/monerometrics-net/json-ld/monerometrics-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monerometrics-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/monerometrics-net/vocabulary/monerometrics-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monerometrics-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monerometrics-net/data-model/monerometrics-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monerometrics-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/monerometrics-net/errors/monerometrics-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monerometrics-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monerometrics-net/conformance/monerometrics-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monerometrics-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monerometrics-net/llms/monerometrics-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monerometrics-net-llms.txt
- group: other
  href: https://artifacts.apis.io/monerometrics-net/a2a/monerometrics-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monerometrics-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/monerometrics-net/well-known/monerometrics-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monerometrics-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/monerometrics-net/hosts/monerometrics-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monerometrics-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/monerometrics-net/vendors/monerometrics-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monerometrics-net-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://monerometrics.net/docs
- group: auth
  href: https://artifacts.apis.io/monerometrics-net/security/monerometrics-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monerometrics-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monerometrics.net/
created: '2026-11-19'
description: 'monerometrics-net is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://monerometrics.net/og-image.png?v=4
json_schemas:
- name: BlockDetailResponse
  property_count: 18
  slug: monerometrics-net-block-detail-response
- name: NewsResponse
  property_count: 4
  slug: monerometrics-net-news-response
- name: OrderBookResponse
  property_count: 14
  slug: monerometrics-net-order-book-response
- name: PriceResponse
  property_count: 19
  slug: monerometrics-net-price-response
- name: ProvenanceResponse
  property_count: 9
  slug: monerometrics-net-provenance-response
- name: SpreadResponse
  property_count: 16
  slug: monerometrics-net-spread-response
jsonld:
- class_count: 58
  name: Monerometrics Net Context
  property_count: 224
  slug: monerometrics-net-context
layout: provider
modified: '2026-11-19'
name: monerometrics-net
nav: Providers
network: true
overview: 'monerometrics-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Chain API, Mining pools API, Network API, and 3 more. Tagged areas include Company.


  The monerometrics-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  monerometrics-net''s developer surface includes API reference and 15 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: monerometrics-net API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: monerometrics-net-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 28.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: monerometrics-net Domain Security
  slug: monerometrics-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: monerometrics-net-chain-search-and-detail
  slug: monerometrics-net-chain-search-and-detail
  url: https://artifacts.apis.io/monerometrics-net/skills/monerometrics-net-chain-search-and-detail.md
slug: monerometrics-net
tags:
- Company
website: https://monerometrics.net/
---
