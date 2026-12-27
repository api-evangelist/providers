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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: The Driscoll Agentic Access
  operation_count: 10
  slug: the-driscoll-com-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://the-driscoll.com
  baseurl_source: declared
  description: Dynamic, read-only indicative availability, nightly amounts and booking constraints. A published amount does not make a date available and is not a final booking-platform price.
  name: The Driscoll Availability API
  slug: the-driscoll-com-availability-api
- baseURL: https://the-driscoll.com
  baseurl_source: declared
  description: Machine-readable descriptions of the public API surfaces.
  name: The Driscoll Discovery API
  slug: the-driscoll-com-discovery-api
- baseURL: https://the-driscoll.com
  baseurl_source: declared
  description: Static, read-only owner-attested property facts and curated guest-safe technical support.
  name: The Driscoll Knowledge API
  slug: the-driscoll-com-knowledge-api
- baseURL: https://the-driscoll.com
  baseurl_source: declared
  description: Cross-vendor read-only Model Context Protocol tools for public property information and indicative stay interpretation.
  name: The Driscoll MCP API
  slug: the-driscoll-com-mcp-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/the-driscoll-com/capabilities/the-driscoll-com-capability-edges.yml
  title: The Driscoll Business Capability Map
  type: CapabilityMap
  url: capabilities/the-driscoll-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/the-driscoll-com/agentic-access/the-driscoll-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-driscoll-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/rules/the-driscoll-com-rules.yml
  title: ''
  type: Spectral
  url: rules/the-driscoll-com-rules.yml
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/json-ld/the-driscoll-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-driscoll-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/vocabulary/the-driscoll-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-driscoll-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/data-model/the-driscoll-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-driscoll-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/errors/the-driscoll-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-driscoll-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-driscoll-com/conformance/the-driscoll-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-driscoll-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-driscoll-com/llms/the-driscoll-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-driscoll-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-driscoll-com/mcp/the-driscoll-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-driscoll-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-driscoll-com/well-known/the-driscoll-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-driscoll-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-driscoll-com/hosts/the-driscoll-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-driscoll-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/the-driscoll-com/security/the-driscoll-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-driscoll-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://the-driscoll.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://the-driscoll.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://the-driscoll.com/contact/
- group: company
  title: ''
  type: About
  url: https://the-driscoll.com/about/
created: '2026-11-25'
description: The Driscoll is a family‑heritage property in East Tamworth, NSW, offering smart, modern accommodation that blends historic charm with contemporary comforts. The site details its multi‑generational story, smart‑home features, and local attractions, positioning itself as a unique home‑away‑from‑home for families, professionals, and event visitors.
image: https://the-driscoll.com/wp-content/uploads/2026/04/FRP-20260327-013-scaled.jpg
json_schemas:
- name: AvailabilityDocument
  property_count: 22
  slug: the-driscoll-com-availability-document
- name: KnowledgeResponse
  property_count: 3
  slug: the-driscoll-com-knowledge-response
- name: McpJsonRpcRequest
  property_count: 4
  slug: the-driscoll-com-mcp-json-rpc-request
- name: McpJsonRpcResponse
  property_count: 4
  slug: the-driscoll-com-mcp-json-rpc-response
- name: SectionResponse
  property_count: 4
  slug: the-driscoll-com-section-response
jsonld:
- class_count: 17
  name: The Driscoll Com Context
  property_count: 66
  slug: the-driscoll-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at the-driscoll.com.
  name: The Driscoll MCP Server
  slug: the-driscoll-com-mcp-yml
modified: '2026-11-25'
name: The Driscoll
nav: Providers
network: true
overview: 'The Driscoll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Availability API, Discovery API, Knowledge API, and 1 more. Tagged areas include Hospitality, Accommodation, Smart Home, Family Heritage, and East Tamworth.


  The The Driscoll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: The Driscoll API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: the-driscoll-com-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Driscoll Domain Security
  slug: the-driscoll-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-driscoll-com
tags:
- Hospitality
- Accommodation
- Smart Home
- Family Heritage
- East Tamworth
website: https://the-driscoll.com/
---
