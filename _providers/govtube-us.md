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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GovTube Agentic Access
  operation_count: 8
  slug: govtube-us-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Citations API from GovTube — 1 operation(s) for citations.
  name: GovTube Citations API
  slug: govtube-us-citations-api
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Coverage API from GovTube — 1 operation(s) for coverage.
  name: GovTube Coverage API
  slug: govtube-us-coverage-api
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Healthz API from GovTube — 1 operation(s) for healthz.
  name: GovTube Healthz API
  slug: govtube-us-healthz-api
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Search API from GovTube — 1 operation(s) for search.
  name: GovTube Search API
  slug: govtube-us-search-api
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Speakers API from GovTube — 1 operation(s) for speakers.
  name: GovTube Speakers API
  slug: govtube-us-speakers-api
- baseURL: https://api.govtube.us
  baseurl_source: declared
  description: The Videos API from GovTube — 3 operation(s) for videos.
  name: GovTube Videos API
  slug: govtube-us-videos-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/govtube-us/agentic-access/govtube-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govtube-us-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/govtube-us/rules/govtube-us-rules.yml
  title: ''
  type: Spectral
  url: rules/govtube-us-rules.yml
- group: design
  href: https://artifacts.apis.io/govtube-us/json-ld/govtube-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govtube-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/govtube-us/vocabulary/govtube-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govtube-us-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/govtube-us/data-model/govtube-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govtube-us-data-model.yml
- group: design
  href: https://artifacts.apis.io/govtube-us/errors/govtube-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govtube-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govtube-us/conformance/govtube-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govtube-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govtube-us/llms/govtube-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govtube-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/govtube-us/mcp/govtube-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/govtube-us-mcp.yml
- group: other
  href: https://artifacts.apis.io/govtube-us/hosts/govtube-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govtube-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/govtube-us/vendors/govtube-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govtube-us-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://govtube.us/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://api.govtube.us/docs
- group: auth
  href: https://artifacts.apis.io/govtube-us/security/govtube-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govtube-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govtube.us/
created: '2026-11-10'
description: GovTube is a searchable platform that indexes official U.S. government video content, allowing users to find every instance where a word or phrase was spoken by officials. The service provides free, ad‑free access with citations and playback from any point in the video.
image: https://govtube.us/opengraph-image.png?opengraph-image.1z1mkqk93w8rq.png
json_schemas:
- name: CitationResult
  property_count: 28
  slug: govtube-us-citation-result
- name: CoverageInfo
  property_count: 15
  slug: govtube-us-coverage-info
- name: SearchResponse
  property_count: 9
  slug: govtube-us-search-response
- name: SpeakerProfile
  property_count: 7
  slug: govtube-us-speaker-profile
- name: VideoDetail
  property_count: 2
  slug: govtube-us-video-detail
- name: VideoResult
  property_count: 6
  slug: govtube-us-video-result
jsonld:
- class_count: 45
  name: Govtube Us Context
  property_count: 209
  slug: govtube-us-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.govtube.us.
  name: GovTube MCP Server
  slug: govtube-us-mcp-yml
modified: '2026-11-10'
name: GovTube
nav: Providers
network: true
overview: 'GovTube publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Citations API, Coverage API, Healthz API, and 3 more. Tagged areas include Search, Government, Video, and Free.


  The GovTube catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GovTube''s developer surface includes API reference and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: GovTube API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: govtube-us-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 25.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/govtube-us/govtube-us-2026-12-08T213014.png
security:
- kind: domain-security
  name: GovTube Domain Security
  slug: govtube-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govtube-us
tags:
- Search
- Government
- Video
- Free
website: https://govtube.us/
---
