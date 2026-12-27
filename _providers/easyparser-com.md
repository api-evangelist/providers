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
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: easyparser-com Agentic Access
  operation_count: 4
  slug: easyparser-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://realtime.easyparser.com
  baseurl_source: declared
  description: Realtime Amazon data operations
  name: easyparser-com Amazon API
  phrasing_intents:
  - id: getRealtimeRequest
    intent: Get realtime Amazon product data
    question: How do I get the best sellers rank for an ASIN?
  phrasing_ops: 1
  slug: easyparser-com-amazon-api
- baseURL: https://realtime.easyparser.com
  baseurl_source: declared
  description: Asynchronous submission and result retrieval
  name: easyparser-com Bulk API
  phrasing_intents:
  - id: submitBulkRequest
    intent: Submit a batch of Amazon data extraction jobs
    question: How do I extract product data from Amazon in bulk?
  - id: getBulkQuery
    intent: Check the status of a bulk query
    question: Has my bulk Amazon data extraction finished?
  - id: getBulkQueryResults
    intent: Get parsed data from a completed bulk query
    question: Where do I download the parsed product data from a finished bulk query?
  phrasing_ops: 3
  slug: easyparser-com-bulk-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/easyparser-com/capabilities/easyparser-com-capability-edges.yml
  title: easyparser-com Business Capability Map
  type: CapabilityMap
  url: capabilities/easyparser-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/easyparser-com/agentic-access/easyparser-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easyparser-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/easyparser-com/plans/easyparser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyparser-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easyparser-com/rules/easyparser-com-rules.yml
  title: ''
  type: Spectral
  url: rules/easyparser-com-rules.yml
- group: design
  href: https://artifacts.apis.io/easyparser-com/json-ld/easyparser-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easyparser-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/easyparser-com/vocabulary/easyparser-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easyparser-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easyparser-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easyparser-com/data-model/easyparser-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easyparser-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/easyparser-com/authentication/easyparser-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyparser-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/easyparser-com/errors/easyparser-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easyparser-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easyparser-com/conformance/easyparser-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easyparser-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easyparser-com/llms/easyparser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyparser-com-llms.txt
- group: build
  href: https://artifacts.apis.io/easyparser-com/mcp/easyparser-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/easyparser-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/easyparser-com/mcp/easyparser-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easyparser-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easyparser-com/well-known/easyparser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easyparser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/easyparser-com/hosts/easyparser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easyparser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/easyparser-com/vendors/easyparser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easyparser-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://easyparser.gitbook.io/easyparser-documentation/getting-started
- group: auth
  href: https://artifacts.apis.io/easyparser-com/security/easyparser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyparser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easyparser.com/
- group: company
  title: ''
  type: Blog
  url: https://easyparser.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://easyparser.gitbook.io/easyparser-documentation/
- group: start
  title: ''
  type: Login
  url: https://app.easyparser.com
- group: commercial
  title: ''
  type: Pricing
  url: https://easyparser.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easyparser.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.easyparser.com/signup?source=hero_free_plan
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easyparser.com/policies/terms-service
- group: docs
  title: ''
  type: OpenAPI
  url: https://easyparser.com/openapi.json
- group: commercial
  href: https://artifacts.apis.io/easyparser-com/terms/easyparser-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easyparser-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easyparser-com/privacy/easyparser-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easyparser-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easyparser-com/eligibility/easyparser-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easyparser-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easyparser-com/ai-preferences/easyparser-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easyparser-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easyparser-com/data-license/easyparser-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easyparser-com-data-license.yml
created: '2026-10-30'
description: Easyparser provides a real‑time Amazon product data extraction API. It offers endpoints to retrieve product details, offers, search results, and rankings as clean JSON, eliminating IP blocks and CAPTCHAs. The service supports both immediate realtime queries authenticated via an API key in the query string and bulk/data‑service operations authenticated via an api‑key header. Documentation and OpenAPI spec are publicly available.
finops:
- has_sources: true
  method: derived
  name: easyparser-com Finops
  primary_unit: ''
  service_category: ''
  slug: easyparser-com-finops
  template: true
image: https://easyparser.com/assets/img/thumbnail-xl.jpg
json_schemas:
- name: BulkOperationResult
  property_count: 0
  slug: easyparser-com-bulk-operation-result
- name: BulkRequest
  property_count: 0
  slug: easyparser-com-bulk-request
- name: BulkResponse
  property_count: 4
  slug: easyparser-com-bulk-response
- name: QueryResponse
  property_count: 3
  slug: easyparser-com-query-response
- name: ResponseEnvelope
  property_count: 5
  slug: easyparser-com-response-envelope
jsonld:
- class_count: 74
  name: Easyparser Com Context
  property_count: 181
  slug: easyparser-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.easyparser.com requiring an API key.
  name: easyparser-com MCP Server
  slug: easyparser-com-mcp-yml
modified: '2026-10-30'
name: easyparser-com
nav: Providers
network: true
overview: 'easyparser-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Amazon API and Bulk API. Tagged areas include Company, Amazon, Web Scraping, Real-Time, and Data Extraction.


  The easyparser-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  easyparser-com''s developer surface includes authentication, getting-started guide, engineering blog, documentation, pricing, signup flow, and 27 more developer resources.'
plans:
- name: easyparser-com Plans Pricing
  plan_count: 1
  slug: easyparser-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: easyparser-com Rate Limits
  slug: easyparser-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: easyparser-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: easyparser-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/easyparser-com/easyparser-com-2026-11-03T131233.png
security:
- kind: authentication
  name: easyparser-com Authentication
  slug: easyparser-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: easyparser-com Domain Security
  slug: easyparser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: easyparser-com-realtime
  slug: easyparser-com-realtime
  url: https://artifacts.apis.io/easyparser-com/skills/easyparser-com-realtime.md
slug: easyparser-com
tags:
- Company
- Amazon
- Web Scraping
- Real-Time
- Data Extraction
website: https://easyparser.com/
---
