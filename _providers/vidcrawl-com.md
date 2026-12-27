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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: VidCrawl Agentic Access
  operation_count: 6
  slug: vidcrawl-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The Account API from VidCrawl, for account.
  name: VidCrawl Account API
  slug: vidcrawl-com-account-api
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The Agent API from VidCrawl, for agent.
  name: VidCrawl Agent API
  slug: vidcrawl-com-agent-api
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The Discovery API from VidCrawl, for discovery.
  name: VidCrawl Discovery API
  slug: vidcrawl-com-discovery-api
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The System API from VidCrawl, for system.
  name: VidCrawl System API
  slug: vidcrawl-com-system-api
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The Video Context API from VidCrawl, for video context.
  name: VidCrawl Video Context API
  slug: vidcrawl-com-video-context-api
- baseURL: https://vidcrawl.com
  baseurl_source: declared
  description: The Visual Inspection API from VidCrawl, for visual inspection.
  name: VidCrawl Visual Inspection API
  slug: vidcrawl-com-visual-inspection-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/vidcrawl-com/capabilities/vidcrawl-com-capability-edges.yml
  title: VidCrawl Business Capability Map
  type: CapabilityMap
  url: capabilities/vidcrawl-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://vidcrawl.com/docs/json
- group: agent
  href: https://artifacts.apis.io/vidcrawl-com/agentic-access/vidcrawl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidcrawl-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/rules/vidcrawl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vidcrawl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/json-ld/vidcrawl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidcrawl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/vocabulary/vidcrawl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidcrawl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/data-model/vidcrawl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidcrawl-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vidcrawl-com/authentication/vidcrawl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidcrawl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/errors/vidcrawl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidcrawl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidcrawl-com/conformance/vidcrawl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidcrawl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidcrawl-com/llms/vidcrawl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidcrawl-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidcrawl-com/mcp/vidcrawl-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidcrawl-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vidcrawl-com/well-known/vidcrawl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidcrawl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidcrawl-com/hosts/vidcrawl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidcrawl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidcrawl-com/vendors/vidcrawl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidcrawl-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vidcrawl.com/mcp
- group: auth
  href: https://artifacts.apis.io/vidcrawl-com/security/vidcrawl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidcrawl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidcrawl.com
- group: docs
  title: ''
  type: APIReference
  url: https://vidcrawl.com/api-reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidcrawl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidcrawl.com/privacy
created: '2026-12-02'
description: VidCrawl provides a Video Context API that transforms video content into structured markdown and JSON for AI agents. It extracts timestamped transcripts, storyboards, and sharp frames from platforms like YouTube, TikTok, and Instagram, enabling agents to read and reason over video context without processing raw video data.
image: https://vidcrawl.com/og.png
json_schemas:
- name: AccountResponse
  property_count: 4
  slug: vidcrawl-com-account-response
- name: AgentResponse
  property_count: 8
  slug: vidcrawl-com-agent-response
- name: FramesResponse
  property_count: 5
  slug: vidcrawl-com-frames-response
- name: ScrapeResponse
  property_count: 10
  slug: vidcrawl-com-scrape-response
- name: SearchRequest
  property_count: 7
  slug: vidcrawl-com-search-request
- name: SearchResponse
  property_count: 5
  slug: vidcrawl-com-search-response
jsonld:
- class_count: 11
  name: Vidcrawl Com Context
  property_count: 39
  slug: vidcrawl-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at vidcrawl.com.
  name: VidCrawl MCP Server
  slug: vidcrawl-com-mcp-yml
modified: '2026-12-02'
name: VidCrawl
nav: Providers
network: true
overview: 'VidCrawl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Agent API, Discovery API, and 3 more. Tagged areas include Company, Video, Artificial Intelligence, and Context.


  The VidCrawl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VidCrawl''s developer surface includes documentation, authentication, getting-started guide, API reference, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: VidCrawl API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: vidcrawl-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VidCrawl Authentication
  slug: vidcrawl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VidCrawl Domain Security
  slug: vidcrawl-com-domain-security
  summary_line: TLSv1.3
slug: vidcrawl-com
tags:
- Company
- Video
- Artificial Intelligence
- Context
website: https://vidcrawl.com
---
