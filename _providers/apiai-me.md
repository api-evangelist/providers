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
    agentic_access: false
    agentic_commerce: false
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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Complete reference for the apiai.me API pipelines and AI orchestration platform. Authentication, image generation, background removal, pipeline orchestration, batch processing, and MCP integration — w
  name: apiai.me API
  slug: apiai-me-api-2
- description: 'apiai-me API as documented publicly: 103 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: apiai-me API
  slug: apiai-me-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/apiai-me/rules/apiai-me-rules.yml
  title: ''
  type: Spectral
  url: rules/apiai-me-rules.yml
- group: design
  href: https://artifacts.apis.io/apiai-me/json-ld/apiai-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiai-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiai-me/vocabulary/apiai-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiai-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apiai-me/data-model/apiai-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiai-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiai-me/conformance/apiai-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiai-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiai-me/llms/apiai-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiai-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiai-me/mcp/apiai-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiai-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apiai-me/well-known/apiai-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiai-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiai-me/hosts/apiai-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiai-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiai-me/vendors/apiai-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiai-me-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://apiai.me/articles/category/media
- group: auth
  href: https://artifacts.apis.io/apiai-me/security/apiai-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiai-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiai.me/
- group: docs
  title: ''
  type: Documentation
  url: https://apiai.me/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apiai.me/docs
- group: operate
  title: ''
  type: Support
  url: https://apiai.me/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://apiai.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apiai.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiai.me/privacy
- group: start
  title: ''
  type: SignUp
  url: https://apiai.me/dashboard
- group: commercial
  href: https://artifacts.apis.io/apiai-me/terms/apiai-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiai-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apiai-me/privacy/apiai-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiai-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apiai-me/eligibility/apiai-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apiai-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apiai-me/ai-preferences/apiai-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apiai-me-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apiai-me/data-license/apiai-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiai-me-data-license.yml
created: '2026-10-30'
description: apiai.me provides an API‑first platform that lets developers chain together AI models, deterministic tools, and quality‑check steps into a single pipeline. With a single REST call you can invoke image generation, background removal, video creation, and custom model orchestration, receiving finished assets instantly. The service offers a dashboard for building pipelines visually and a robust API for programmatic integration, targeting AI‑driven applications and automation workflows.
image: https://apiai.me/static/assets/og-image.png?v=2
json_schemas:
- name: GetApiV1WorkflowsResponse
  property_count: 13
  slug: apiai-me-get-api-v1-workflows-response
- name: GetWorkflowsResponse
  property_count: 13
  slug: apiai-me-get-workflows-response
- name: PostApiV1QualityGateResponse
  property_count: 8
  slug: apiai-me-post-api-v1-quality-gate-response
- name: PostFlowsRequest
  property_count: 5
  slug: apiai-me-post-flows-request
- name: PostQualityGateRequest
  property_count: 5
  slug: apiai-me-post-quality-gate-request
- name: PostV1EvalRunRequest
  property_count: 5
  slug: apiai-me-post-v1-eval-run-request
jsonld:
- class_count: 59
  name: Apiai Me Context
  property_count: 62
  slug: apiai-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at apiai.me.
  name: apiai-me MCP Server
  slug: apiai-me-mcp-yml
modified: '2026-10-30'
name: apiai-me
nav: Providers
network: true
overview: 'apiai-me is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Orchestration, Automation, and Platform.


  The apiai-me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  apiai-me''s developer surface includes documentation, API reference, support, pricing, signup flow, and 20 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 0
  name: apiai-me Rate Limits
  slug: apiai-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: apiai-me API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: apiai-me-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apiai-me/apiai-me-2026-11-03T120935.png
security:
- kind: domain-security
  name: apiai-me Domain Security
  slug: apiai-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apiai-me
tags:
- Company
- Artificial Intelligence
- Orchestration
- Automation
- Platform
website: https://apiai.me/
---
