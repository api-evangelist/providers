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
    agentic_commerce: self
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KnowFulham Agentic Access
  operation_count: 10
  slug: knowfulham-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://knowfulham.com
  baseurl_source: declared
  description: The Agent API from KnowFulham — 2 operation(s) for agent.
  name: KnowFulham Agent API
  slug: knowfulham-com-agent-api
- baseURL: https://knowfulham.com
  baseurl_source: declared
  description: The Places API from KnowFulham — 3 operation(s) for places.
  name: KnowFulham Places API
  slug: knowfulham-com-places-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/knowfulham-com/capabilities/knowfulham-com-capability-edges.yml
  title: KnowFulham Business Capability Map
  type: CapabilityMap
  url: capabilities/knowfulham-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/knowfulham-com/agentic-access/knowfulham-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowfulham-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knowfulham-com/rules/knowfulham-com-rules.yml
  title: ''
  type: Spectral
  url: rules/knowfulham-com-rules.yml
- group: design
  href: https://artifacts.apis.io/knowfulham-com/json-ld/knowfulham-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knowfulham-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/knowfulham-com/vocabulary/knowfulham-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knowfulham-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/knowfulham-com/data-model/knowfulham-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knowfulham-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/knowfulham-com/errors/knowfulham-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowfulham-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowfulham-com/conformance/knowfulham-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowfulham-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowfulham-com/llms/knowfulham-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowfulham-com-llms.txt
- group: build
  href: https://artifacts.apis.io/knowfulham-com/mcp/knowfulham-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/knowfulham-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/knowfulham-com/mcp/knowfulham-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowfulham-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knowfulham-com/well-known/knowfulham-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowfulham-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowfulham-com/hosts/knowfulham-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowfulham-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowfulham-com/vendors/knowfulham-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowfulham-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowfulham.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowfulham.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://knowfulham.com/guides
- group: company
  title: ''
  type: Blog
  url: https://knowfulham.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://knowfulham.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/knowfulham-com/security/knowfulham-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowfulham-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowfulham.com/
created: '2026-11-13'
description: KnowFulham is a curated guide to the best places in Fulham, London, offering detailed information on coffee shops, restaurants, pubs, parks, and hidden corners across SW6, W6, and W14. The site provides practical details, maps, and recommendations for locals and visitors seeking the finest experiences in this vibrant neighbourhood.
image: https://knowfulham.com/opengraph-image?dc75bd215f6cbe4f
json_schemas:
- name: AgentPlaceSearch
  property_count: 7
  slug: knowfulham-com-agent-place-search
- name: NearbyPlace
  property_count: 18
  slug: knowfulham-com-nearby-place
- name: PlacePreview
  property_count: 22
  slug: knowfulham-com-place-preview
- name: Place
  property_count: 26
  slug: knowfulham-com-place
jsonld:
- class_count: 7
  name: Knowfulham Com Context
  property_count: 39
  slug: knowfulham-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at knowfulham.com.
  name: KnowFulham MCP Server
  slug: knowfulham-com-mcp-yml
modified: '2026-11-13'
name: KnowFulham
nav: Providers
network: true
overview: 'KnowFulham publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Places API. Tagged areas include Company.


  The KnowFulham catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KnowFulham''s developer surface includes documentation, engineering blog, API reference, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: KnowFulham API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 1
  slug: knowfulham-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/knowfulham-com/knowfulham-com-2026-12-08T223127.png
security:
- kind: domain-security
  name: KnowFulham Domain Security
  slug: knowfulham-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: knowfulham-com
tags:
- Company
website: https://knowfulham.com/
---
