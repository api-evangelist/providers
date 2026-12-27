---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://http.ingest.getuserfeedback.com
  baseurl_source: declared
  description: 'GetUserFeedback API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GetUserFeedback API
  slug: getuserfeedback-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/getuserfeedback-com/capabilities/getuserfeedback-com-capability-edges.yml
  title: GetUserFeedback Business Capability Map
  type: CapabilityMap
  url: capabilities/getuserfeedback-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getuserfeedback-com/plans/getuserfeedback-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getuserfeedback-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getuserfeedback-com/rules/getuserfeedback-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getuserfeedback-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getuserfeedback-com/json-ld/getuserfeedback-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getuserfeedback-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getuserfeedback-com/vocabulary/getuserfeedback-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getuserfeedback-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getuserfeedback-com/data-model/getuserfeedback-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getuserfeedback-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getuserfeedback-com/authentication/getuserfeedback-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getuserfeedback-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getuserfeedback-com/conformance/getuserfeedback-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getuserfeedback-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getuserfeedback-com/hosts/getuserfeedback-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getuserfeedback-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getuserfeedback-com/vendors/getuserfeedback-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getuserfeedback-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getuserfeedback.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getuserfeedback.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getuserfeedback.com/pricing
- group: start
  title: ''
  type: Login
  url: https://getuserfeedback.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://getuserfeedback.com/docs/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://getuserfeedback.com/docs
- group: company
  title: ''
  type: Blog
  url: https://getuserfeedback.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://getuserfeedback.com/docs/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getuserfeedback
- group: auth
  href: https://artifacts.apis.io/getuserfeedback-com/security/getuserfeedback-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getuserfeedback-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getuserfeedback.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getuserfeedback/agent-plugin
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://getuserfeedback.com/docs/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GetUserFeedback provides an in‑app micro‑survey tool for SaaS product managers, enabling product‑market fit through optimized widgets and templates that capture user insights, guide development, and build trust with customers.
image: https://getuserfeedback.com/opengraph-image
json_schemas:
- name: GetApiV1ApikeyFlowVersionsFlowversionidResponse
  property_count: 1
  slug: getuserfeedback-com-get-api-v1-apikey-flow-versions-flowversionid-response
- name: GetApiV1ApikeyFlowsFlowidResponse
  property_count: 1
  slug: getuserfeedback-com-get-api-v1-apikey-flows-flowid-response
- name: PostApiV1ApikeyTrpcResponseSubmitRequest
  property_count: 5
  slug: getuserfeedback-com-post-api-v1-apikey-trpc-response-submit-request
- name: PostApiV1ApikeyTrpcResponseSubmitResponse
  property_count: 5
  slug: getuserfeedback-com-post-api-v1-apikey-trpc-response-submit-response
jsonld:
- class_count: 4
  name: Getuserfeedback Com Context
  property_count: 6
  slug: getuserfeedback-com-context
layout: provider
modified: '2026-11-10'
name: GetUserFeedback
nav: Providers
network: true
overview: 'GetUserFeedback is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Surveys, Product Management, Feedback, and In-App.


  The GetUserFeedback catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetUserFeedback''s developer surface includes authentication, pricing, getting-started guide, documentation, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: GetUserFeedback Plans Pricing
  plan_count: 3
  slug: getuserfeedback-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: GetUserFeedback API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: getuserfeedback-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 37.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.1
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 38.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getuserfeedback-com/getuserfeedback-com-2026-12-08T212235.png
security:
- kind: authentication
  name: GetUserFeedback Authentication
  slug: getuserfeedback-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GetUserFeedback Domain Security
  slug: getuserfeedback-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getuserfeedback-com
tags:
- Software-as-a-Service
- Surveys
- Product Management
- Feedback
- In-App
website: https://getuserfeedback.com/
---
