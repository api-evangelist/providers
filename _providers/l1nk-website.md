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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for creating and managing short links, QR codes, and analytics. Documentation is at https://l1nk.website/api/docs. No machine‑readable contract was found.
  name: L1NK API
  slug: l1nk-api
- description: 'L1NK API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: L1NK API
  slug: l1nk-website-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/l1nk-website/plans/l1nk-website-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/l1nk-website-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/l1nk-website/rules/l1nk-website-rules.yml
  title: ''
  type: Spectral
  url: rules/l1nk-website-rules.yml
- group: design
  href: https://artifacts.apis.io/l1nk-website/json-ld/l1nk-website-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/l1nk-website-context.jsonld
- group: design
  href: https://artifacts.apis.io/l1nk-website/vocabulary/l1nk-website-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/l1nk-website-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/l1nk-website/data-model/l1nk-website-data-model.yml
  title: ''
  type: DataModel
  url: data-model/l1nk-website-data-model.yml
- group: auth
  href: https://artifacts.apis.io/l1nk-website/security/l1nk-website-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/l1nk-website-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/l1nk-website/authentication/l1nk-website-authentication.yml
  title: ''
  type: Authentication
  url: authentication/l1nk-website-authentication.yml
- group: design
  href: https://artifacts.apis.io/l1nk-website/conformance/l1nk-website-conformance.yml
  title: ''
  type: Conformance
  url: conformance/l1nk-website-conformance.yml
- group: agent
  href: https://artifacts.apis.io/l1nk-website/llms/l1nk-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/l1nk-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/l1nk-website/mcp/l1nk-website-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/l1nk-website-mcp.yml
- group: auth
  href: https://artifacts.apis.io/l1nk-website/well-known/l1nk-website-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/l1nk-website-security.txt
- group: auth
  href: https://artifacts.apis.io/l1nk-website/well-known/l1nk-website-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/l1nk-website-app-security.txt
- group: agent
  href: https://artifacts.apis.io/l1nk-website/well-known/l1nk-website-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/l1nk-website-well-known.yml
- group: other
  href: https://artifacts.apis.io/l1nk-website/hosts/l1nk-website-hosts.yml
  title: ''
  type: Hosts
  url: hosts/l1nk-website-hosts.yml
- group: other
  href: https://artifacts.apis.io/l1nk-website/vendors/l1nk-website-vendors.yml
  title: ''
  type: Vendors
  url: vendors/l1nk-website-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://l1nk.website/en/help/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://l1nk.website/en/solutions/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://l1nk.website/en/whats-new
- group: auth
  href: https://artifacts.apis.io/l1nk-website/security/l1nk-website-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/l1nk-website-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/l1nk-website/security/l1nk-website-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/l1nk-website-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://l1nk.website/
- group: docs
  title: ''
  type: Documentation
  url: https://l1nk.website/ayuda/
- group: docs
  title: ''
  type: APIReference
  url: https://l1nk.website/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://l1nk.website/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://l1nk.website/legal/terminos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://l1nk.website/legal/privacidad.html
coverage:
  checked: '2026-11-14'
  detail: Documentation exists but no OpenAPI/AsyncAPI/GraphQL spec was found despite probing known locations.
  evidence:
  - status: 0
    url: https://api.l1nk.website/openapi.json
  - status: 0
    url: https://l1nk.website/openapi.json
  - status: 0
    url: https://app.l1nk.website/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: L1NK provides a short‑link service that emphasizes human traffic over bots. It offers customizable short URLs, QR codes, analytics on real visitors, and advanced features like password protection, expiration, and domain‑owning options. The platform integrates with AI assistants such as Claude and ChatGPT via its MCP, and supplies a REST API for developers to create and manage links programmatically. Documentation, pricing, and support are available on its site.
image: https://l1nk.website/og.png
json_schemas:
- name: GetApiAnalyticsDailyResponse
  property_count: 6
  slug: l1nk-website-get-api-analytics-daily-response
- name: GetApiAnalyticsDimensionsResponse
  property_count: 7
  slug: l1nk-website-get-api-analytics-dimensions-response
- name: GetApiStatsShortcodeResponse
  property_count: 10
  slug: l1nk-website-get-api-stats-shortcode-response
- name: PatchApiLinksShortcodeRequest
  property_count: 8
  slug: l1nk-website-patch-api-links-shortcode-request
- name: PostApiWebhooksIdProbarResponse
  property_count: 4
  slug: l1nk-website-post-api-webhooks-id-probar-response
- name: PostApiWebhooksRequest
  property_count: 2
  slug: l1nk-website-post-api-webhooks-request
jsonld:
- class_count: 10
  name: L1Nk Website Context
  property_count: 37
  slug: l1nk-website-context
layout: provider
mcp_servers:
- description: Remote MCP server at l1nk.website.
  name: L1NK MCP Server
  slug: l1nk-website-mcp-yml
modified: '2026-11-14'
name: L1NK
nav: Providers
network: true
overview: 'L1NK is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Short Links, URL Shorteners, Analytics, QR Codes, and AI Integration.


  The L1NK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  L1NK''s developer surface includes authentication, support, changelog, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: L1NK Plans Pricing
  plan_count: 2
  slug: l1nk-website-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: L1NK API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: l1nk-website-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 36.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 23.8
  previous_composite: 38.5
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/l1nk-website/l1nk-website-2026-12-08T223735.png
security:
- kind: authentication
  name: L1NK Authentication
  slug: l1nk-website-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: L1NK Domain Security
  slug: l1nk-website-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: L1NK Vulnerability Disclosure
  slug: l1nk-website-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: l1nk-website
tags:
- Short Links
- URL Shorteners
- Analytics
- QR Codes
- AI Integration
website: https://l1nk.website/
---
