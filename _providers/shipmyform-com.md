---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only REST API for form submissions, available on paid plans. Provides endpoints to read forms and submissions over HTTPS with a Bearer API key.
  name: ShipMyForm REST API
  slug: shipmyform-rest-api
- description: 'ShipMyForm API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShipMyForm API
  slug: shipmyform-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/shipmyform-com/plans/shipmyform-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipmyform-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shipmyform-com/rules/shipmyform-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipmyform-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipmyform-com/json-ld/shipmyform-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipmyform-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipmyform-com/vocabulary/shipmyform-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipmyform-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shipmyform-com/data-model/shipmyform-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipmyform-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shipmyform-com/conformance/shipmyform-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipmyform-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipmyform-com/llms/shipmyform-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipmyform-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shipmyform-com/mcp/shipmyform-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipmyform-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shipmyform-com/well-known/shipmyform-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipmyform-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipmyform-com/hosts/shipmyform-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipmyform-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipmyform-com/vendors/shipmyform-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipmyform-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipmyform.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipmyform.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://shipmyform.com/pricing
- group: start
  title: ''
  type: Login
  url: https://shipmyform.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://shipmyform.com/docs
- group: auth
  href: https://artifacts.apis.io/shipmyform-com/security/shipmyform-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipmyform-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipmyform.com/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation describes the REST API but does not publish an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://shipmyform.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShipMyForm provides a no‑code form backend for static websites, allowing developers to capture form submissions without building a server. It offers free and paid plans, spam protection, webhook integrations, and SDKs for popular frameworks. Users can create forms instantly, receive email notifications, and connect to tools like Slack, Google Sheets, and Zapier. The service emphasizes privacy, security, and easy integration for static site generators and modern web apps.
image: https://shipmyform.com/opengraph-image?0e87ff04b38e7447
json_schemas:
- name: GetApiV1FormsResponse
  property_count: 3
  slug: shipmyform-com-get-api-v1-forms-response
- name: GetFormsFormidSubmissionsResponse
  property_count: 5
  slug: shipmyform-com-get-forms-formid-submissions-response
- name: PostApiContactRequest
  property_count: 2
  slug: shipmyform-com-post-api-contact-request
- name: PostApiContactResponse
  property_count: 1
  slug: shipmyform-com-post-api-contact-response
- name: PostFFormidRequest
  property_count: 5
  slug: shipmyform-com-post-fformid-request
- name: PostFFormidResponse
  property_count: 1
  slug: shipmyform-com-post-fformid-response
jsonld:
- class_count: 9
  name: Shipmyform Com Context
  property_count: 14
  slug: shipmyform-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at shipmyform.com requiring an API key.
  name: ShipMyForm MCP Server
  slug: shipmyform-com-mcp-yml
modified: '2026-11-24'
name: ShipMyForm
nav: Providers
network: true
overview: 'ShipMyForm is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Form Backend, Static Sites, No-Code, Webhook, and Integration.


  The ShipMyForm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShipMyForm''s developer surface includes pricing, documentation, and 16 more developer resources.'
plans:
- name: ShipMyForm Plans Pricing
  plan_count: 3
  slug: shipmyform-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ShipMyForm API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 1
  slug: shipmyform-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShipMyForm Domain Security
  slug: shipmyform-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipmyform-com
tags:
- Form Backend
- Static Sites
- No-Code
- Webhook
- Integration
website: https://shipmyform.com/
---
