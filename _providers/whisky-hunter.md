---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Whisky Hunter Agentic Access
  operation_count: 3
  slug: whisky-hunter-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://whiskyhunter.net/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Auctions API from Whisky Hunter — 1 operation(s) for auctions.
  name: Whisky Hunter Auctions API
  slug: whisky-hunter-auctions-api
- baseURL: https://whiskyhunter.net/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Distilleries API from Whisky Hunter — 2 operation(s) for distilleries.
  name: Whisky Hunter Distilleries API
  slug: whisky-hunter-distilleries-api
artifact_total: 21
collections:
- collection_type: open
  name: Whisky Hunter Auctions API
  slug: open-whisky-hunter-auctions-api
- collection_type: open
  name: Whisky Hunter Auctions Distilleries API
  slug: open-whisky-hunter-distilleries-api
- collection_type: open
  name: Whisky Hunter API
  slug: open-whisky-hunter
common:
- group: other
  href: https://artifacts.apis.io/whisky-hunter/capabilities/whisky-hunter-capability-edges.yml
  title: Whisky Hunter Business Capability Map
  type: CapabilityMap
  url: capabilities/whisky-hunter-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/whisky-hunter/plans/whisky-hunter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whisky-hunter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whisky-hunter/rate-limits/whisky-hunter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whisky-hunter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whisky-hunter/finops/whisky-hunter-finops.yml
  title: ''
  type: FinOps
  url: finops/whisky-hunter-finops.yml
- group: agent
  href: https://artifacts.apis.io/whisky-hunter/agentic-access/whisky-hunter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whisky-hunter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whisky-hunter/security/whisky-hunter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whisky-hunter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whiskyhunter.net
- group: other
  title: ''
  type: API
  url: https://whiskyhunter.net/api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/whisky-hunter/refs/heads/main/openapi/whisky-hunter-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/whisky-hunter/refs/heads/main/vocabulary/whisky-hunter-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/whisky-hunter/refs/heads/main/json-ld/whisky-hunter-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/whisky-hunter/refs/heads/main/rules/whisky-hunter-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://whiskyhunter.net/blog/
created: '2025-02-24'
description: Whisky Hunter is a market research and data platform for whisky collectors, investors, traders, and enthusiasts that aggregates historical auction data from 28 online whisky auction sites into a single database. It tracks trading volumes, winning bids, lot counts, and per-distillery statistics. All trading volumes and winning bids are stated in GBP (£). The Whisky Hunter API provides free, public access to this auction data with no authentication required.
examples:
- key_count: 2
  name: Whisky Hunter Get Auctions Data Example
  slug: whisky-hunter-get-auctions-data-example
- key_count: 2
  name: Whisky Hunter Get Distillery Data Example
  slug: whisky-hunter-get-distillery-data-example
- key_count: 2
  name: Whisky Hunter List Distilleries Example
  slug: whisky-hunter-list-distilleries-example
finops:
- has_sources: false
  method: generated
  name: Whisky Hunter Finops
  primary_unit: request
  service_category: API
  slug: whisky-hunter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whisky-hunter.png
json_schemas:
- name: Whisky Hunter Auction Data Point
  property_count: 9
  slug: whisky-hunter-auction-data
- name: Whisky Hunter Distillery
  property_count: 3
  slug: whisky-hunter-distillery
json_structures:
- name: Whisky Hunter Auction Data Structure
  property_count: 0
  slug: whisky-hunter-auction-data-structure
- name: Whisky Hunter Distillery Structure
  property_count: 0
  slug: whisky-hunter-distillery-structure
jsonld:
- class_count: 40
  name: Whisky Hunter Context
  property_count: 0
  slug: whisky-hunter-context
layout: provider
mcp_servers:
- description: Remote MCP server at whiskyhunter.net over HTTP.
  name: Whisky Hunter MCP Server
  slug: whisky-hunter
modified: '2026-05-19'
name: Whisky Hunter
nav: Providers
network: true
overview: 'Whisky Hunter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Auctions API and Distilleries API. Tagged areas include Whisky, Spirits, Auctions, Market Data, and Collectors.


  The Whisky Hunter catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Whisky Hunter''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Whisky Hunter Plans Pricing
  plan_count: 3
  slug: whisky-hunter-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Whisky Hunter Rate Limits
  slug: whisky-hunter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whisky Hunter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: whisky-hunter-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Whisky Hunter API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 7
  slug: whisky-hunter-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 57.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/whisky-hunter/whisky-hunter-2026-06-20T201439.png
security:
- kind: domain-security
  name: Whisky Hunter Domain Security
  slug: whisky-hunter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: whisky-hunter
tags:
- Whisky
- Spirits
- Auctions
- Market Data
- Collectors
- Investor
website: https://whiskyhunter.net
---
