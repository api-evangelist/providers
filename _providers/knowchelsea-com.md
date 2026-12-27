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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 21.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Places API for curated Chelsea locations.
  name: KnowChelsea Places API
  slug: places
- description: 'KnowChelsea API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: KnowChelsea API
  slug: knowchelsea-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/knowchelsea-com/capabilities/knowchelsea-com-capability-edges.yml
  title: KnowChelsea Business Capability Map
  type: CapabilityMap
  url: capabilities/knowchelsea-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/knowchelsea-com/rules/knowchelsea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/knowchelsea-com-rules.yml
- group: design
  href: https://artifacts.apis.io/knowchelsea-com/json-ld/knowchelsea-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knowchelsea-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/knowchelsea-com/vocabulary/knowchelsea-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knowchelsea-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/knowchelsea-com/data-model/knowchelsea-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knowchelsea-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/knowchelsea-com/conformance/knowchelsea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowchelsea-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowchelsea-com/llms/knowchelsea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowchelsea-com-llms.txt
- group: build
  href: https://artifacts.apis.io/knowchelsea-com/mcp/knowchelsea-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/knowchelsea-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/knowchelsea-com/mcp/knowchelsea-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowchelsea-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knowchelsea-com/well-known/knowchelsea-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowchelsea-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowchelsea-com/hosts/knowchelsea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowchelsea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowchelsea-com/vendors/knowchelsea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowchelsea-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://knowchelsea.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/knowchelsea-com/security/knowchelsea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowchelsea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowchelsea.com/
- group: company
  title: ''
  type: About
  url: https://knowchelsea.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowchelsea.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowchelsea.com/terms
- group: company
  title: ''
  type: Blog
  url: https://knowchelsea.com/blog
- group: docs
  title: ''
  type: Guides
  url: https://knowchelsea.com/guides
created: '2026-11-13'
description: KnowChelsea is a curated guide to the Chelsea neighbourhood in London, offering a living map of local places, best‑of lists, guides and editorial picks. It provides up‑to‑date information on cafés, restaurants, pubs, parks and other amenities, with monthly checks for closures and dead links, aiming to help residents and visitors discover the area.
image: https://knowchelsea.com/opengraph-image?dc75bd215f6cbe4f
json_schemas:
- name: GetApiPlacesResponse
  property_count: 1
  slug: knowchelsea-com-get-api-places-response
- name: GetApiPlacesSlugResponse
  property_count: 2
  slug: knowchelsea-com-get-api-places-slug-response
jsonld:
- class_count: 2
  name: Knowchelsea Com Context
  property_count: 0
  slug: knowchelsea-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at knowchelsea.com.
  name: KnowChelsea MCP Server
  slug: knowchelsea-com-mcp-yml
modified: '2026-11-13'
name: KnowChelsea
nav: Providers
network: true
overview: 'KnowChelsea is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Community, guide, London, Neighborhood, and Travel.


  The KnowChelsea catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KnowChelsea''s developer surface includes API reference, engineering blog, and 18 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: KnowChelsea API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: knowchelsea-com-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowchelsea-com/knowchelsea-com-2026-12-08T223126.png
security:
- kind: domain-security
  name: KnowChelsea Domain Security
  slug: knowchelsea-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: knowchelsea-com
tags:
- Community
- guide
- London
- Neighborhood
- Travel
website: https://knowchelsea.com/
---
