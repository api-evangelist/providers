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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Real‑time streaming API providing market data events via AsyncAPI.
  name: Synoptic Streaming API
  slug: synoptic-streaming-api
- baseURL: https://api.synoptic.com
  baseurl_source: declared
  description: Synoptic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Synoptic API
  slug: synoptic-com-api
artifact_total: 13
asyncapis:
- description: WebSocket API for subscribing to stream posts, publishing stream posts, publishing source posts with JSON Schema validation, publishing labelled time series points, and subscribing to time series upda
  name: Synoptic WebSocket API
  slug: synoptic-com-asyncapi
- description: WebSocket API for subscribing to stream posts, publishing stream posts, publishing source posts with JSON Schema validation, publishing labelled time series points, and subscribing to time series upda
  name: Synoptic WebSocket API
  slug: synoptic-com-dev-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/synoptic-com/capabilities/synoptic-com-capability-edges.yml
  title: Synoptic Business Capability Map
  type: CapabilityMap
  url: capabilities/synoptic-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/synoptic-com/vendors/synoptic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synoptic-com-vendors.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/rules/synoptic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/synoptic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/json-ld/synoptic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synoptic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/synoptic-com/vocabulary/synoptic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synoptic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/data-model/synoptic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synoptic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/conventions/synoptic-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/synoptic-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/conventions/synoptic-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synoptic-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/synoptic-com/conformance/synoptic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synoptic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synoptic-com/llms/synoptic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synoptic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/synoptic-com/well-known/synoptic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synoptic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/synoptic-com/hosts/synoptic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synoptic-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synoptic.com/terms
- group: start
  title: ''
  type: Login
  url: https://synoptic.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.synoptic.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.synoptic.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synoptic.com/s/rest/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synoptic.com/s/ai-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://dev.synoptic.com/
- group: auth
  href: https://artifacts.apis.io/synoptic-com/security/synoptic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synoptic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synoptic.com/
created: '2026-11-26'
description: Synoptic provides a real‑time data API that aggregates news, filings, social media posts, and other market‑moving information into a unified stream. Traders, AI agents, and applications can subscribe to low‑latency feeds to act on events the moment they are published. The platform offers both REST and WebSocket endpoints, customizable streams, and a marketplace for data providers. Synoptic aims to reduce the time from headline to actionable insight, supporting financial, media, and research use cases.
image: https://framerusercontent.com/images/QqqvWJDg7qmPUYROlUWfy4ygu2s.png
json_schemas:
- name: GetV1StreamPackagesStreampackageidStreamsResponse
  property_count: 7
  slug: synoptic-com-get-v1-stream-packages-streampackageid-streams-response
- name: GetV1StreamsStreamidPostPostidResponse
  property_count: 9
  slug: synoptic-com-get-v1-streams-streamid-post-postid-response
- name: GetV1StreamsStreamidRejectTargetsResponse
  property_count: 4
  slug: synoptic-com-get-v1-streams-streamid-reject-targets-response
- name: GetV1StreamsStreamidResponse
  property_count: 8
  slug: synoptic-com-get-v1-streams-streamid-response
- name: PostV1StreamsStreamidPostRequest
  property_count: 6
  slug: synoptic-com-post-v1-streams-streamid-post-request
- name: PostV1StreamsStreamidPostResponse
  property_count: 9
  slug: synoptic-com-post-v1-streams-streamid-post-response
jsonld:
- class_count: 15
  name: Synoptic Com Context
  property_count: 27
  slug: synoptic-com-context
layout: provider
modified: '2026-11-26'
name: Synoptic
nav: Providers
network: true
overview: 'Synoptic is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Streaming API, and 1 more. Tagged areas include Company, Real-Time Data, Finance, News API, and WebSocket.


  The Synoptic catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Synoptic''s developer surface includes engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Synoptic API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: synoptic-com-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 37.1
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synoptic Domain Security
  slug: synoptic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: synoptic-com
tags:
- Company
- Real-Time Data
- Finance
- News API
- WebSocket
website: https://synoptic.com/
---
