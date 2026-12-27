---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StreamRank Agentic Access
  operation_count: 14
  slug: streamrank-io-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- description: StreamRank provides a daily trending list across major streaming services such as Netflix, Prime Video, Disney+, and more. The API offers endpoints to retrieve top‑10 charts, breakout picks, title sea
  name: StreamRank API
  slug: streamrank-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Catalog API from StreamRank — 2 operation(s) for catalog.
  name: StreamRank Catalog API
  slug: streamrank-io-catalog-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Channel Charts API from StreamRank — 1 operation(s) for channel charts.
  name: StreamRank Channel Charts API
  slug: streamrank-io-channel-charts-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Channels API from StreamRank — 1 operation(s) for channels.
  name: StreamRank Channels API
  slug: streamrank-io-channels-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Charts API from StreamRank — 1 operation(s) for charts.
  name: StreamRank Charts API
  slug: streamrank-io-charts-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Titles API from StreamRank — 3 operation(s) for titles.
  name: StreamRank Titles API
  slug: streamrank-io-titles-api
- baseURL: https://streamrank.io
  baseurl_source: declared
  description: The Trending API from StreamRank — 6 operation(s) for trending.
  name: StreamRank Trending API
  slug: streamrank-io-trending-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/streamrank-io/agentic-access/streamrank-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamrank-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/streamrank-io/plans/streamrank-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamrank-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamrank-io/rules/streamrank-io-rules.yml
  title: ''
  type: Spectral
  url: rules/streamrank-io-rules.yml
- group: design
  href: https://artifacts.apis.io/streamrank-io/json-ld/streamrank-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streamrank-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/streamrank-io/vocabulary/streamrank-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streamrank-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/streamrank-io/data-model/streamrank-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamrank-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/streamrank-io/errors/streamrank-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamrank-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamrank-io/conformance/streamrank-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamrank-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streamrank-io/llms/streamrank-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamrank-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/streamrank-io/well-known/streamrank-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamrank-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamrank-io/hosts/streamrank-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamrank-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamrank-io/vendors/streamrank-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamrank-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://streamrank.io/login
- group: auth
  href: https://artifacts.apis.io/streamrank-io/authentication/streamrank-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamrank-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/streamrank-io/security/streamrank-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamrank-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamrank.io/
created: '2026-11-25'
description: 'streamrank-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://streamrank.io/opengraph-image?4dc1625e1b724c4c
jsonld:
- class_count: 10
  name: Streamrank Io Context
  property_count: 35
  slug: streamrank-io-context
layout: provider
modified: '2026-11-25'
name: StreamRank
nav: Providers
network: true
overview: 'StreamRank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Channel Charts API, Channels API, and 4 more. Tagged areas include Streaming and Data.


  The StreamRank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StreamRank''s developer surface includes authentication and 15 more developer resources.'
plans:
- name: StreamRank Plans Pricing
  plan_count: 1
  slug: streamrank-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: StreamRank API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: streamrank-io-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 31.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: StreamRank Authentication
  slug: streamrank-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StreamRank Domain Security
  slug: streamrank-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: streamrank-io
tags:
- Streaming
- Data
website: https://streamrank.io/
---
