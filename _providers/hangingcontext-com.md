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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Hanging Context Agentic Access
  operation_count: 13
  slug: hangingcontext-com-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://hangingcontext.com
  baseurl_source: declared
  description: Ask a question in plain words.
  name: Hanging Context Ask API
  slug: hangingcontext-com-ask-api
- baseURL: https://hangingcontext.com
  baseurl_source: declared
  description: Feeds for readers that poll.
  name: Hanging Context Feeds API
  slug: hangingcontext-com-feeds-api
- baseURL: https://hangingcontext.com
  baseurl_source: declared
  description: The MCP server.
  name: Hanging Context MCP API
  slug: hangingcontext-com-mcp-api
- baseURL: https://hangingcontext.com
  baseurl_source: declared
  description: Reuse terms.
  name: Hanging Context Policy API
  slug: hangingcontext-com-policy-api
- baseURL: https://hangingcontext.com
  baseurl_source: declared
  description: Stories and lists of stories.
  name: Hanging Context Stories API
  slug: hangingcontext-com-stories-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/hangingcontext-com/capabilities/hangingcontext-com-capability-edges.yml
  title: Hanging Context Business Capability Map
  type: CapabilityMap
  url: capabilities/hangingcontext-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hangingcontext-com/agentic-access/hangingcontext-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hangingcontext-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/rules/hangingcontext-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hangingcontext-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/json-ld/hangingcontext-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hangingcontext-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/vocabulary/hangingcontext-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hangingcontext-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/data-model/hangingcontext-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hangingcontext-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/errors/hangingcontext-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hangingcontext-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hangingcontext-com/conformance/hangingcontext-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hangingcontext-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hangingcontext-com/llms/hangingcontext-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hangingcontext-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hangingcontext-com/a2a/hangingcontext-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hangingcontext-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/hangingcontext-com/mcp/hangingcontext-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hangingcontext-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hangingcontext-com/mcp/hangingcontext-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hangingcontext-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hangingcontext-com/well-known/hangingcontext-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hangingcontext-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hangingcontext-com/hosts/hangingcontext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hangingcontext-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hangingcontext.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hangingcontext.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hangingcontext.com/sources/pricing-culture-auctions/
- group: company
  title: ''
  type: Newsroom
  url: https://hangingcontext.com/press/
- group: docs
  title: ''
  type: APIReference
  url: https://hangingcontext.com/developers/
- group: auth
  href: https://artifacts.apis.io/hangingcontext-com/security/hangingcontext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hangingcontext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hangingcontext.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hangingcontext.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Hanging Context provides fresh, AI‑generated stories that turn the latest Synorb manifests into readable narratives. Updated every 12 hours, each claim links back to its original source, ensuring provenance and traceability for agents and developers.
image: https://hangingcontext.com/card.a2d60fe7.png
json_schemas:
- name: AskAnswer
  property_count: 5
  slug: hangingcontext-com-ask-answer
- name: AskHelp
  property_count: 8
  slug: hangingcontext-com-ask-help
- name: LatestStories
  property_count: 6
  slug: hangingcontext-com-latest-stories
- name: McpInfo
  property_count: 11
  slug: hangingcontext-com-mcp-info
- name: RoundupList
  property_count: 4
  slug: hangingcontext-com-roundup-list
- name: Story
  property_count: 11
  slug: hangingcontext-com-story
jsonld:
- class_count: 14
  name: Hangingcontext Com Context
  property_count: 67
  slug: hangingcontext-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hangingcontext.com.
  name: Hanging Context MCP Server
  slug: hangingcontext-com-mcp-yml
modified: '2026-11-10'
name: Hanging Context
nav: Providers
network: true
overview: 'Hanging Context publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ask API, Feeds API, MCP API, and 2 more. Tagged areas include Artificial Intelligence, News, Stories, Synorb, and Data.


  The Hanging Context catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hanging Context''s developer surface includes pricing, API reference, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Hanging Context API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: hangingcontext-com-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.88
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 13.3
    discoverability: 86.7
    operational_transparency: 0.0
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hangingcontext-com/hangingcontext-com-2026-12-08T213833.png
security:
- kind: domain-security
  name: Hanging Context Domain Security
  slug: hangingcontext-com-domain-security
  summary_line: TLSv1.3
slug: hangingcontext-com
tags:
- Artificial Intelligence
- News
- Stories
- Synorb
- Data
website: https://hangingcontext.com/
---
