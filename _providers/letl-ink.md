---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Link shortener REST API providing endpoints for creating, managing, and tracking short links, including analytics and webhook configuration.
  name: Letlink API
  slug: letlink-api
- description: 'Letlink API as documented publicly: 43 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Letlink API
  slug: letl-ink-api
artifact_total: 15
asyncapis:
- description: ''
  name: Letl Ink Webhooks
  slug: letl-ink-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/letl-ink/plans/letl-ink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/letl-ink-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/rules/letl-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/letl-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/json-ld/letl-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/letl-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/letl-ink/vocabulary/letl-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/letl-ink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/asyncapi/letl-ink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/letl-ink-webhooks.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/data-model/letl-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/letl-ink-data-model.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/conventions/letl-ink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/letl-ink-conventions.yml
- group: auth
  href: https://artifacts.apis.io/letl-ink/authentication/letl-ink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/letl-ink-authentication.yml
- group: design
  href: https://artifacts.apis.io/letl-ink/conformance/letl-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/letl-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/letl-ink/llms/letl-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letl-ink-llms.txt
- group: agent
  href: https://artifacts.apis.io/letl-ink/mcp/letl-ink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/letl-ink-mcp.yml
- group: other
  href: https://artifacts.apis.io/letl-ink/hosts/letl-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letl-ink-hosts.yml
- group: other
  href: https://artifacts.apis.io/letl-ink/vendors/letl-ink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letl-ink-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letl.ink/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://letl.ink/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letl.ink/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://letl.ink/pricing
- group: start
  title: ''
  type: Login
  url: https://letl.ink/login
- group: auth
  href: https://artifacts.apis.io/letl-ink/security/letl-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letl-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letl.ink/
coverage:
  checked: '2026-11-15'
  detail: The provider's REST API documentation page does not expose an OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://letl.ink/help-center/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Letlink is a free link shortener service that provides click analytics, custom domains, QR code generation, and AI‑assisted link management. It records detailed click data such as country, device, browser, referrer, and UTM parameters, and offers routing rules, webhooks, and an MCP server for AI assistants. The platform supports multiple plans, a free tier, and integrates with popular tools like Slack, Teams, and Google Analytics.
image: https://letl.ink/img/og-card.png?v=2
json_schemas:
- name: GetAnalyticsSummaryResponse
  property_count: 19
  slug: letl-ink-get-analytics-summary-response
- name: GetApiV1AuthMeResponse
  property_count: 4
  slug: letl-ink-get-api-v1-auth-me-response
- name: GetApiV1LinksResponse
  property_count: 4
  slug: letl-ink-get-api-v1-links-response
- name: GetApiV1MeResponse
  property_count: 4
  slug: letl-ink-get-api-v1-me-response
- name: PostApiV1ConversionsResponse
  property_count: 1
  slug: letl-ink-post-api-v1-conversions-response
- name: PostLinksRequest
  property_count: 23
  slug: letl-ink-post-links-request
jsonld:
- class_count: 45
  name: Letl Ink Context
  property_count: 105
  slug: letl-ink-context
layout: provider
mcp_servers:
- description: Remote MCP server at letl.ink requiring an API key.
  name: Letlink MCP Server
  slug: letl-ink-mcp-yml
modified: '2026-11-15'
name: Letlink
nav: Providers
network: true
overview: 'Letlink is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Link Shortener, Analytics, Custom Domains, and QR Codes.


  The Letlink catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Letlink''s developer surface includes authentication, support, pricing, and 17 more developer resources.'
plans:
- name: Letlink Plans Pricing
  plan_count: 7
  slug: letl-ink-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Letlink API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: letl-ink-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 35.7
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/letl-ink/letl-ink-2026-12-08T224438.png
security:
- kind: authentication
  name: Letlink Authentication
  slug: letl-ink-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Letlink Domain Security
  slug: letl-ink-domain-security
  summary_line: TLSv1.3 · DMARC
slug: letl-ink
tags:
- Company
- Link Shortener
- Analytics
- Custom Domains
- QR Codes
website: https://letl.ink/
---
