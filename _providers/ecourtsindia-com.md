---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Complete eCourts API documentation providing endpoints for case search, CNR lookup, cause lists, court orders, and AI analysis.
  name: eCourts API
  slug: ecourts-api
- baseURL: https://webapi.ecourtsindia.com
  baseurl_source: declared
  description: eCourtsIndia API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: eCourtsIndia API
  slug: ecourtsindia-com-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/ecourtsindia-com/rate-limits/ecourtsindia-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecourtsindia-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecourtsindia-com/plans/ecourtsindia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecourtsindia-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ecourtsindia-com/rules/ecourtsindia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ecourtsindia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ecourtsindia-com/json-ld/ecourtsindia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecourtsindia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecourtsindia-com/vocabulary/ecourtsindia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecourtsindia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ecourtsindia-com/data-model/ecourtsindia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecourtsindia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecourtsindia-com/conformance/ecourtsindia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecourtsindia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecourtsindia-com/llms/ecourtsindia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecourtsindia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ecourtsindia-com/a2a/ecourtsindia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ecourtsindia-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/ecourtsindia-com/mcp/ecourtsindia-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ecourtsindia-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ecourtsindia-com/mcp/ecourtsindia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecourtsindia-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecourtsindia-com/well-known/ecourtsindia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecourtsindia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecourtsindia-com/hosts/ecourtsindia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecourtsindia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecourtsindia-com/vendors/ecourtsindia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecourtsindia-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecourtsindia-com/security/ecourtsindia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecourtsindia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecourtsindia.com
- group: docs
  title: ''
  type: Documentation
  url: https://ecourtsindia.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ecourtsindia.com/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ecourtsindia.com/api/pricing
- group: agent
  title: ''
  type: MCP
  url: https://ecourtsindia.com/api/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecourtsindia.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecourtsindia.com/privacy
coverage:
  checked: '2026-12-06'
  detail: Documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://ecourtsindia.com/api/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: eCourtsIndia provides a RESTful API that gives programmatic access to Indian court case records across district and high courts. The service includes searchable case data, court details, and supports integration via a JSON‑based API hosted at https://webapi.ecourtsindia.com. Documentation, pricing, and an MCP server for AI assistants are publicly available.
json_schemas:
- name: GetApiPartnerCaseCnrOrderAiFilenameResponse
  property_count: 5
  slug: ecourtsindia-com-get-api-partner-case-cnr-order-ai-filename-response
- name: GetApiPartnerCaseCnrOrderFilenameResponse
  property_count: 5
  slug: ecourtsindia-com-get-api-partner-case-cnr-order-filename-response
- name: GetApiPartnerFirFirsFiridPdfResponse
  property_count: 2
  slug: ecourtsindia-com-get-api-partner-fir-firs-firid-pdf-response
- name: GetApiPartnerFirPdfResponse
  property_count: 2
  slug: ecourtsindia-com-get-api-partner-fir-pdf-response
- name: GetApiPartnerFirRequestsFetchrequestidResponse
  property_count: 11
  slug: ecourtsindia-com-get-api-partner-fir-requests-fetchrequestid-response
- name: GetApiPartnerSearchResponse
  property_count: 4
  slug: ecourtsindia-com-get-api-partner-search-response
jsonld:
- class_count: 41
  name: Ecourtsindia Com Context
  property_count: 55
  slug: ecourtsindia-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ecourtsindia.com.
  name: eCourtsIndia MCP Server
  slug: ecourtsindia-com-mcp-yml
modified: '2026-12-06'
name: eCourtsIndia
nav: Providers
network: true
overview: 'eCourtsIndia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Courts, Legal Tech, and India.


  The eCourtsIndia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eCourtsIndia''s developer surface includes documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: eCourtsIndia Plans Pricing
  plan_count: 9
  slug: ecourtsindia-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: eCourtsIndia Rate Limits
  slug: ecourtsindia-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: eCourtsIndia API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 7
  slug: ecourtsindia-com-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 16.3
    discoverability: 73.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eCourtsIndia Domain Security
  slug: ecourtsindia-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ecourtsindia-com
tags:
- Company
- Courts
- Legal Tech
- India
website: https://ecourtsindia.com
---
