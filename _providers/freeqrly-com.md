---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Static QR code generation via GET endpoint; dynamic codes with auth.
  name: FreeQrly HTTP API
  slug: freeqrly-http-api
- description: 'FreeQrly API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FreeQrly API
  slug: freeqrly-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/freeqrly-com/plans/freeqrly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freeqrly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freeqrly-com/rules/freeqrly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freeqrly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freeqrly-com/json-ld/freeqrly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freeqrly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/freeqrly-com/vocabulary/freeqrly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freeqrly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freeqrly-com/data-model/freeqrly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freeqrly-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/freeqrly-com/conformance/freeqrly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeqrly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeqrly-com/llms/freeqrly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeqrly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freeqrly-com/mcp/freeqrly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freeqrly-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/freeqrly-com/hosts/freeqrly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeqrly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeqrly-com/vendors/freeqrly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeqrly-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://freeqrly.com/login/
- group: auth
  href: https://artifacts.apis.io/freeqrly-com/security/freeqrly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeqrly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeqrly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://freeqrly.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://freeqrly.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://freeqrly.com/blog/
- group: company
  title: ''
  type: About
  url: https://freeqrly.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freeqrly.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freeqrly.com/terms/
coverage:
  checked: '2026-11-09'
  detail: Developers page provides only HTML docs with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://freeqrly.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FreeQrly provides a free QR code generator that creates static QR codes directly in the browser without sign‑up, watermark, or expiry. The service also offers dynamic QR codes with optional free account and a Pro tier for unlimited use. Features include batch generation, logo embedding, style presets, and a built‑in scanner, all designed for privacy and offline operation. The platform targets personal, business, and commercial use cases such as business cards, event invitations, real‑estate listings, and Wi‑Fi sharing, emphasizing data never leaves the user's device for static codes.
image: https://freeqrly.com/og.png
json_schemas:
- name: DeleteApiCodesAb3X9QzResponse
  property_count: 4
  slug: freeqrly-com-delete-api-codes-ab3-x9-qz-response
- name: GetApiCodesAb3X9QzStatsResponse
  property_count: 4
  slug: freeqrly-com-get-api-codes-ab3-x9-qz-stats-response
- name: GetApiMeCodesResponse
  property_count: 4
  slug: freeqrly-com-get-api-me-codes-response
- name: GetApiQrResponse
  property_count: 4
  slug: freeqrly-com-get-api-qr-response
- name: PatchApiCodesAb3X9QzResponse
  property_count: 4
  slug: freeqrly-com-patch-api-codes-ab3-x9-qz-response
- name: PostMcpRequest
  property_count: 4
  slug: freeqrly-com-post-mcp-request
jsonld:
- class_count: 9
  name: Freeqrly Com Context
  property_count: 6
  slug: freeqrly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at freeqrly.com.
  name: FreeQrly MCP Server
  slug: freeqrly-com-mcp-yml
modified: '2026-11-08'
name: FreeQrly
nav: Providers
network: true
overview: 'FreeQrly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Privacy, No Sign Up, and Static Generation.


  The FreeQrly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FreeQrly''s developer surface includes documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: FreeQrly Plans Pricing
  plan_count: 3
  slug: freeqrly-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: FreeQrly API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: freeqrly-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 29.3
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
screenshot: https://apis.io/screenshots/freeqrly-com/freeqrly-com-2026-12-08T210803.png
security:
- kind: domain-security
  name: FreeQrly Domain Security
  slug: freeqrly-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: freeqrly-com
tags:
- QR Codes
- Privacy
- No Sign Up
- Static Generation
website: https://freeqrly.com/
---
