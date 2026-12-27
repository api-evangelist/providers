---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Ceramic Agentic Access
  operation_count: 30
  slug: ceramic-agentic-access
  summary_line: 30 operations · 4 acting
api_count: 1
apis:
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Config API from Ceramic — 1 operation(s) for config.
  name: Ceramic Config API
  slug: ceramic-config-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Debug API from Ceramic — 1 operation(s) for debug.
  name: Ceramic Debug API
  slug: ceramic-debug-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Events API from Ceramic — 2 operation(s) for events.
  name: Ceramic Events API
  slug: ceramic-events-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Experimental API from Ceramic — 2 operation(s) for experimental.
  name: Ceramic Experimental API
  slug: ceramic-experimental-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Feed API from Ceramic — 2 operation(s) for feed.
  name: Ceramic Feed API
  slug: ceramic-feed-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Interests API from Ceramic — 2 operation(s) for interests.
  name: Ceramic Interests API
  slug: ceramic-interests-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Liveness API from Ceramic — 1 operation(s) for liveness.
  name: Ceramic Liveness API
  slug: ceramic-liveness-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Peers API from Ceramic — 1 operation(s) for peers.
  name: Ceramic Peers API
  slug: ceramic-peers-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Streams API from Ceramic — 1 operation(s) for streams.
  name: Ceramic Streams API
  slug: ceramic-streams-api
- baseURL: http://localhost:5101/ceramic
  baseurl_source: declared
  description: The Version API from Ceramic — 1 operation(s) for version.
  name: Ceramic Version API
  slug: ceramic-version-api
artifact_total: 45
collections:
- collection_type: open
  name: Ceramic Config API
  slug: open-ceramic-config-api
- collection_type: open
  name: Ceramic Config Debug API
  slug: open-ceramic-debug-api
- collection_type: open
  name: Ceramic Config Events API
  slug: open-ceramic-events-api
- collection_type: open
  name: Ceramic Config Experimental API
  slug: open-ceramic-experimental-api
- collection_type: open
  name: Ceramic Config Feed API
  slug: open-ceramic-feed-api
- collection_type: open
  name: Ceramic Config Interests API
  slug: open-ceramic-interests-api
- collection_type: open
  name: Ceramic Config Liveness API
  slug: open-ceramic-liveness-api
- collection_type: open
  name: Ceramic Config Peers API
  slug: open-ceramic-peers-api
- collection_type: open
  name: Ceramic Config Streams API
  slug: open-ceramic-streams-api
- collection_type: open
  name: Ceramic Config Version API
  slug: open-ceramic-version-api
common:
- group: commercial
  href: https://artifacts.apis.io/ceramic/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/ceramic/agentic-access/ceramic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ceramic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ceramic/security/ceramic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceramic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ceramic.network/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ceramic.network/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ceramicnetwork
- group: operate
  title: ''
  type: Discord
  url: https://chat.ceramic.network/
- group: operate
  title: ''
  type: Forums
  url: https://forum.ceramic.network/
- group: company
  title: ''
  type: Blog
  url: https://blog.ceramic.network/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ceramicnetwork
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceramic.network/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceramic.network/privacy-policy
- group: commercial
  title: ''
  type: Plans
  url: https://ceramic.network/plans
- group: operate
  title: ''
  type: RateLimits
  url: https://ceramic.network/rate-limits
- group: operate
  title: ''
  type: Status
  url: https://ceramic.network/status
created: '2026-06-13'
description: Ceramic is a decentralized data network built on a protocol for mutable event streams anchored to blockchain. It provides REST APIs for creating and updating mutable data streams, managing decentralized identifiers (DIDs), registering data interests, and reading stream state and events across the composable data network.
examples:
- key_count: 4
  name: Create Event
  slug: create-event
- key_count: 4
  name: Get Event Feed
  slug: get-event-feed
- key_count: 4
  name: Get Event
  slug: get-event
- key_count: 4
  name: Get Network Info
  slug: get-network-info
- key_count: 4
  name: Get Peers
  slug: get-peers
- key_count: 4
  name: Get Stream State
  slug: get-stream-state
- key_count: 4
  name: Register Interest
  slug: register-interest
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://ceramic.network/favicon.ico
json_schemas:
- name: Error response
  property_count: 1
  slug: ErrorResponse
- name: A Ceramic Event
  property_count: 2
  slug: Event
- name: A Ceramic Event Data Payload
  property_count: 1
  slug: EventData
- name: Ceramic Event feed data
  property_count: 2
  slug: EventFeed
- name: Information about multiple events.
  property_count: 3
  slug: EventsGet
- name: A recon interest
  property_count: 4
  slug: Interest
- name: Information about multiple interests.
  property_count: 1
  slug: InterestsGet
- name: Information about the Ceramic network
  property_count: 1
  slug: NetworkInfo
- name: Information about a connected peer
  property_count: 2
  slug: Peer
- name: List of Peers
  property_count: 1
  slug: Peers
- name: State of a Ceramic stream
  property_count: 5
  slug: StreamState
- name: Version
  property_count: 1
  slug: Version
layout: provider
modified: '2026-06-13'
name: Ceramic
nav: Providers
network: true
overview: 'Ceramic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Config API, Debug API, Events API, and 7 more. Tagged areas include Decentralized, Web3, Data Streams, DID, and IPFS.


  The Ceramic catalog on APIs.io includes 1 Spectral governance ruleset.


  Ceramic''s developer surface includes documentation, GitHub presence, engineering blog, status page, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ceramic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ceramic-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 39.1
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ceramic/ceramic-2026-06-20T174136.png
security:
- kind: domain-security
  name: Ceramic Domain Security
  slug: ceramic-domain-security
  summary_line: TLSv1.3
slug: ceramic
tags:
- Decentralized
- Web3
- Data Streams
- DID
- IPFS
- Blockchain
- Event Streaming
- ComposeDB
website: https://ceramic.network/
---
