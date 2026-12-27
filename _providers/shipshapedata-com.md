---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: shipshapedata-com Agentic Access
  operation_count: 13
  slug: shipshapedata-com-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Ai Readiness API from shipshapedata-com — 2 operation(s) for ai readiness.
  name: shipshapedata-com Ai Readiness API
  slug: shipshapedata-com-ai-readiness-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  description: The Batch API from shipshapedata-com — 1 operation(s) for batch.
  name: shipshapedata-com Batch API
  slug: shipshapedata-com-batch-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: The Case Studies API from shipshapedata-com — 2 operation(s) for case studies.
  name: shipshapedata-com Case Studies API
  slug: shipshapedata-com-case-studies-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Contact API from shipshapedata-com — 1 operation(s) for contact.
  name: shipshapedata-com Contact API
  slug: shipshapedata-com-contact-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  description: The Export API from shipshapedata-com — 1 operation(s) for export.
  name: shipshapedata-com Export API
  slug: shipshapedata-com-export-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Industries API from shipshapedata-com — 1 operation(s) for industries.
  name: shipshapedata-com Industries API
  slug: shipshapedata-com-industries-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: The Resources API from shipshapedata-com — 2 operation(s) for resources.
  name: shipshapedata-com Resources API
  slug: shipshapedata-com-resources-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: The Services API from shipshapedata-com — 2 operation(s) for services.
  name: shipshapedata-com Services API
  slug: shipshapedata-com-services-api
- baseURL: https://shipshapedata.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Shipshape Data API API from shipshapedata-com — 1 operation(s) for shipshape data api.
  name: shipshapedata-com Shipshape Data API
  slug: shipshapedata-com-shipshape-data-api-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/shipshapedata-com/agentic-access/shipshapedata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipshapedata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shipshapedata-com/rate-limits/shipshapedata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipshapedata-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/rules/shipshapedata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipshapedata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/json-ld/shipshapedata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipshapedata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/vocabulary/shipshapedata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipshapedata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shipshapedata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/data-model/shipshapedata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipshapedata-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shipshapedata-com/authentication/shipshapedata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipshapedata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shipshapedata-com/scopes/shipshapedata-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shipshapedata-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/errors/shipshapedata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipshapedata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipshapedata-com/conformance/shipshapedata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipshapedata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipshapedata-com/llms/shipshapedata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipshapedata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shipshapedata-com/a2a/shipshapedata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shipshapedata-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/shipshapedata-com/mcp/shipshapedata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/shipshapedata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shipshapedata-com/mcp/shipshapedata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipshapedata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shipshapedata-com/well-known/shipshapedata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipshapedata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipshapedata-com/hosts/shipshapedata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipshapedata-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipshapedata.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipshapedata.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/shipshapedata-com/security/shipshapedata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipshapedata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipshapedata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shipshapedata.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://shipshapedata.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://shipshapedata.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://shipshapedata.com/developers/
- group: operate
  title: ''
  type: Support
  url: https://shipshapedata.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipshapedata
- group: commercial
  href: https://artifacts.apis.io/shipshapedata-com/terms/shipshapedata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shipshapedata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shipshapedata-com/privacy/shipshapedata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shipshapedata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shipshapedata-com/eligibility/shipshapedata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shipshapedata-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shipshapedata-com/data-license/shipshapedata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shipshapedata-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/shipshapedata/agent-tools
created: '2026-10-30'
description: Shipshape Data is a London AI consultancy that builds the data foundation for AI applications. It provides a public read‑only API exposing services, industries, case studies and resources. The keyless API is open CORS, documented with an OpenAPI 3.1 spec, and supports quickstart examples. The company offers strategy, data consultancy, AI development, and data migration services, delivering governed data foundations that support AI from go‑live onward.
image: https://shipshapedata.com/assets/apple-touch-icon.png
json_schemas:
- name: ApiIndex
  property_count: 10
  slug: shipshapedata-com-api-index
- name: Assessment
  property_count: 4
  slug: shipshapedata-com-assessment
- name: BatchResponse
  property_count: 1
  slug: shipshapedata-com-batch-response
- name: BulkExport
  property_count: 8
  slug: shipshapedata-com-bulk-export
- name: Contact
  property_count: 6
  slug: shipshapedata-com-contact
- name: Page
  property_count: 4
  slug: shipshapedata-com-page
- name: ReadinessResult
  property_count: 9
  slug: shipshapedata-com-readiness-result
- name: ResourceSearchPage
  property_count: 4
  slug: shipshapedata-com-resource-search-page
jsonld:
- class_count: 11
  name: Shipshapedata Com Context
  property_count: 49
  slug: shipshapedata-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at shipshapedata.com.
  name: shipshapedata-com MCP Server
  slug: shipshapedata-com-mcp-yml
modified: '2026-10-30'
name: shipshapedata-com
nav: Providers
network: true
overview: 'shipshapedata-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Ai Readiness API, Batch API, Case Studies API, and 6 more. Tagged areas include Artificial Intelligence, Data, Consultancy, and London.


  The shipshapedata-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  shipshapedata-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 27 more developer resources.'
plans:
- name: shipshapedata-com Plans Pricing
  plan_count: 0
  slug: shipshapedata-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: shipshapedata-com Rate Limits
  slug: shipshapedata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: shipshapedata-com API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: shipshapedata-com-rules
scopes:
- name: shipshapedata-com Scopes
  scope_count: 1
  slug: shipshapedata-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 59.8
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipshapedata-com/shipshapedata-com-2026-11-03T143128.png
security:
- kind: authentication
  name: shipshapedata-com Authentication
  slug: shipshapedata-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: shipshapedata-com Domain Security
  slug: shipshapedata-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: get-case-studies
  slug: shipshapedata-com-get-case-studies
  url: https://artifacts.apis.io/shipshapedata-com/skills/shipshapedata-com-get-case-studies.md
- name: list-services
  slug: shipshapedata-com-list-services
  url: https://artifacts.apis.io/shipshapedata-com/skills/shipshapedata-com-list-services.md
slug: shipshapedata-com
tags:
- Artificial Intelligence
- Data
- Consultancy
- London
website: https://shipshapedata.com/
---
