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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AudioAlpha Agentic Access
  operation_count: 23
  slug: audioalpha-io-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://www.audioalpha.io/api/v1
  baseurl_source: declared
  description: Individual episode data
  name: AudioAlpha Episode API
  slug: audioalpha-io-episode-api
- baseURL: https://www.audioalpha.io/api/v1
  baseurl_source: declared
  description: Market-wide sentiment and narrative data
  name: AudioAlpha Market API
  slug: audioalpha-io-market-api
- baseURL: https://www.audioalpha.io/api/v1
  baseurl_source: declared
  description: Personalised feed based on favorites
  name: AudioAlpha Personal API
  slug: audioalpha-io-personal-api
- baseURL: https://www.audioalpha.io/api/v1
  baseurl_source: declared
  description: Podcast discovery and episode listing
  name: AudioAlpha Podcast API
  slug: audioalpha-io-podcast-api
- baseURL: https://www.audioalpha.io/api/v1
  baseurl_source: declared
  description: Asset-level sentiment and signals
  name: AudioAlpha Ticker API
  slug: audioalpha-io-ticker-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/audioalpha-io/capabilities/audioalpha-io-capability-edges.yml
  title: AudioAlpha Business Capability Map
  type: CapabilityMap
  url: capabilities/audioalpha-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audioalpha-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/audioalpha-io/agentic-access/audioalpha-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audioalpha-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/audioalpha-io/rules/audioalpha-io-rules.yml
  title: ''
  type: Spectral
  url: rules/audioalpha-io-rules.yml
- group: design
  href: https://artifacts.apis.io/audioalpha-io/json-ld/audioalpha-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audioalpha-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/audioalpha-io/vocabulary/audioalpha-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audioalpha-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/audioalpha-io/data-model/audioalpha-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audioalpha-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/audioalpha-io/errors/audioalpha-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audioalpha-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audioalpha-io/conformance/audioalpha-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audioalpha-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/audioalpha-io/mcp/audioalpha-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/audioalpha-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/audioalpha-io/mcp/audioalpha-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audioalpha-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/audioalpha-io/well-known/audioalpha-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audioalpha-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/audioalpha-io/hosts/audioalpha-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audioalpha-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/audioalpha-io/vendors/audioalpha-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audioalpha-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/audioalpha-io/authentication/audioalpha-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audioalpha-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/audioalpha-io/security/audioalpha-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audioalpha-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audioalpha.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.audioalpha.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.audioalpha.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.audioalpha.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.audioalpha.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.audioalpha.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://www.audioalpha.io/faq
- group: company
  title: ''
  type: Blog
  url: https://www.audioalpha.io/insights
created: '2026-11-02'
description: AudioAlpha provides a platform that transcribes over 150 finance and cryptocurrency podcasts, extracting more than 85,000 episodes into proprietary narrative metrics, daily market summaries, scenario signals, and offers an API/MCP for developers to integrate measurable market insights into their applications.
image: https://www.audioalpha.io/favicon.ico
json_schemas:
- name: AssetSnapshot
  property_count: 29
  slug: audioalpha-io-asset-snapshot
- name: EpisodeFull
  property_count: 13
  slug: audioalpha-io-episode-full
- name: Episode
  property_count: 11
  slug: audioalpha-io-episode
- name: LeaderboardHighlights
  property_count: 6
  slug: audioalpha-io-leaderboard-highlights
- name: MarketSnapshot
  property_count: 26
  slug: audioalpha-io-market-snapshot
- name: PersonalizedFeed
  property_count: 4
  slug: audioalpha-io-personalized-feed
- name: Quote
  property_count: 9
  slug: audioalpha-io-quote
- name: Signal
  property_count: 11
  slug: audioalpha-io-signal
- name: Transcript
  property_count: 4
  slug: audioalpha-io-transcript
jsonld:
- class_count: 18
  name: Audioalpha Io Context
  property_count: 99
  slug: audioalpha-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at audioalpha.io.
  name: AudioAlpha MCP Server
  slug: audioalpha-io-mcp-yml
modified: '2026-11-02'
name: AudioAlpha
nav: Providers
network: true
overview: 'AudioAlpha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Episode API, Market API, Personal API, and 2 more. Tagged areas include Finance, Podcasts, Transcription, Market Data, and Company.


  The AudioAlpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AudioAlpha''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AudioAlpha API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: audioalpha-io-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 52.8
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/audioalpha-io/audioalpha-io-2026-12-08T193238.png
security:
- kind: authentication
  name: AudioAlpha Authentication
  slug: audioalpha-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AudioAlpha Domain Security
  slug: audioalpha-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: audioalpha-io
tags:
- Finance
- Podcasts
- Transcription
- Market Data
- Company
website: https://audioalpha.io/
---
