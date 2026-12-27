---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: APIs for Celonis process mining platform, documented at the Celonis Developer Center.
  name: Celonis APIs
  slug: celonis-apis
- description: Celonis Deutschland API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Celonis Deutschland API
  slug: celonis-deutschland-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/celonis-deutschland/capabilities/celonis-deutschland-capability-edges.yml
  title: Celonis Deutschland Business Capability Map
  type: CapabilityMap
  url: capabilities/celonis-deutschland-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/celonis-deutschland/rate-limits/celonis-deutschland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/celonis-deutschland-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/rules/celonis-deutschland-rules.yml
  title: ''
  type: Spectral
  url: rules/celonis-deutschland-rules.yml
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/json-ld/celonis-deutschland-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/celonis-deutschland-context.jsonld
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/vocabulary/celonis-deutschland-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/celonis-deutschland-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/data-model/celonis-deutschland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/celonis-deutschland-data-model.yml
- group: operate
  href: https://artifacts.apis.io/celonis-deutschland/changelog/celonis-deutschland-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/celonis-deutschland-changelog.yml
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/conventions/celonis-deutschland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celonis-deutschland-conventions.yml
- group: auth
  href: https://artifacts.apis.io/celonis-deutschland/authentication/celonis-deutschland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celonis-deutschland-authentication.yml
- group: design
  href: https://artifacts.apis.io/celonis-deutschland/conformance/celonis-deutschland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celonis-deutschland-conformance.yml
- group: other
  href: https://artifacts.apis.io/celonis-deutschland/a2a/celonis-deutschland-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/celonis-deutschland-a2a.yml
- group: agent
  href: https://artifacts.apis.io/celonis-deutschland/mcp/celonis-deutschland-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/celonis-deutschland-mcp.yml
- group: other
  href: https://artifacts.apis.io/celonis-deutschland/hosts/celonis-deutschland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celonis-deutschland-hosts.yml
- group: other
  href: https://artifacts.apis.io/celonis-deutschland/vendors/celonis-deutschland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/celonis-deutschland-vendors.yml
- group: auth
  href: https://artifacts.apis.io/celonis-deutschland/security/celonis-deutschland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celonis-deutschland-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.celonis.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.celonis.com/celonis-apis/get-started-with-celonis-apis
- group: operate
  title: ''
  type: Support
  url: https://support.celonis.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celonis.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celonis.com/privacy-policy/
coverage:
  checked: '2026-11-29'
  detail: The Celonis Developer Center provides HTML documentation but no publicly accessible OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.celonis.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Celonis Deutschland is the German branch of Celonis, a leading provider of process mining and execution management software. The company offers a suite of APIs enabling developers to integrate process intelligence, data ingestion, reporting, and AI-driven insights into their applications. Through the Celonis Developer Center, users can access comprehensive documentation, SDKs, and tools for building solutions that leverage Celonis's process mining platform across various industries.
json_schemas:
- name: GetCollectionidStorageidApiRestFacetsFacetidReportingElement
  property_count: 2
  slug: celonis-deutschland-get-collectionid-storageid-api-rest-facets-facetid-reporting-element
- name: GetCollectionidStorageidApiRestFacetsFacetidReportingRespons
  property_count: 2
  slug: celonis-deutschland-get-collectionid-storageid-api-rest-facets-facetid-reporting-respons
- name: GetCollectionidStorageidApiRestFacetsFacetidViewsViewidConfi
  property_count: 2
  slug: celonis-deutschland-get-collectionid-storageid-api-rest-facets-facetid-views-viewid-confi
- name: GetCollectionidStorageidApiRestFacetsFacetidViewsViewidEleme
  property_count: 2
  slug: celonis-deutschland-get-collectionid-storageid-api-rest-facets-facetid-views-viewid-eleme
- name: GetPzShowcaseApiRestFacetsProcessesViewsDiagramConfigRespons
  property_count: 2
  slug: celonis-deutschland-get-pz-showcase-api-rest-facets-processes-views-diagram-config-respons
- name: GetPzShowcaseApiRestFacetsProcessesViewsTreeConfigResponse
  property_count: 2
  slug: celonis-deutschland-get-pz-showcase-api-rest-facets-processes-views-tree-config-response
jsonld:
- class_count: 12
  name: Celonis Deutschland Context
  property_count: 4
  slug: celonis-deutschland-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.celonis.com.
  name: Celonis Deutschland MCP Server
  slug: celonis-deutschland-mcp-yml
modified: '2026-11-29'
name: Celonis Deutschland
nav: Providers
network: true
overview: 'Celonis Deutschland is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Mining, Data Integration, and Artificial Intelligence.


  The Celonis Deutschland catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Celonis Deutschland''s developer surface includes changelog, authentication, documentation, getting-started guide, support, and 15 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Celonis Deutschland Rate Limits
  slug: celonis-deutschland-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Celonis Deutschland API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: celonis-deutschland-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 37.2
    discoverability: 48.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Celonis Deutschland Authentication
  slug: celonis-deutschland-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Celonis Deutschland Domain Security
  slug: celonis-deutschland-domain-security
  summary_line: TLSv1.3 · DMARC
slug: celonis-deutschland
tags:
- Company
- Process Mining
- Data Integration
- Artificial Intelligence
---
