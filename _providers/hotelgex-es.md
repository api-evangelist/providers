---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://app.hotelgex.es/api/v1
  baseurl_source: declared
  description: Direct integration with a hotel's data in JSON for PMS, apps, OTAs and integrators - read the hotel setup (room types, rooms, rate plans), preview and apply setup loads, create, update and cancel book
  name: HotelGEX REST API v1
  slug: hotelgex-rest-api-v1
- description: Open remote MCP server for integrators, usable without an account - search the API documentation, read documentation pages as Markdown, get the OpenAPI reference for each API v1 endpoint, request code
  name: HotelGEX Docs MCP Server
  slug: hotelgex-docs-mcp
- description: Agent surface for travellers - an A2A 1.0 agent (JSON-RPC) and a guest MCP server through which AI assistants search HotelGEX member hotels, check real availability and price, prepare and confirm dire
  name: HotelGEX Agent Network (A2A and guest MCP)
  slug: hotelgex-agent-network
- description: Connection through which a hotel keeps managing prices and allotments in its Channex channel manager while HotelGEX acts as one more channel, receiving availability, prices and restrictions and return
  name: HotelGEX Channex Open Channel
  slug: hotelgex-channex-open-channel
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/hotelgex-es/integrations/hotelgex-es-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hotelgex-es-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/hotelgex-es/rate-limits/hotelgex-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotelgex-es-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotelgex-es/plans/hotelgex-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotelgex-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/rules/hotelgex-es-rules.yml
  title: ''
  type: Spectral
  url: rules/hotelgex-es-rules.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/json-ld/hotelgex-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hotelgex-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/hotelgex-es/vocabulary/hotelgex-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotelgex-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hotelgex-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/data-model/hotelgex-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotelgex-es-data-model.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/conventions/hotelgex-es-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hotelgex-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/conventions/hotelgex-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hotelgex-es-conventions.yml
- group: start
  href: https://artifacts.apis.io/hotelgex-es/sandbox/hotelgex-es-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hotelgex-es-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hotelgex-es/authentication/hotelgex-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelgex-es-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hotelgex-es/scopes/hotelgex-es-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hotelgex-es-scopes.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/lifecycle/hotelgex-es-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hotelgex-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/errors/hotelgex-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotelgex-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotelgex-es/conformance/hotelgex-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotelgex-es-conformance.yml
- group: other
  href: https://artifacts.apis.io/hotelgex-es/a2a/hotelgex-es-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hotelgex-es-a2a.yml
- group: build
  href: https://artifacts.apis.io/hotelgex-es/mcp/hotelgex-es-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hotelgex-es-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hotelgex-es/well-known/hotelgex-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelgex-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelgex-es/hosts/hotelgex-es-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hotelgex-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelgex-es/vendors/hotelgex-es-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hotelgex-es-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hotelgex-es/security/hotelgex-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelgex-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelgex.es/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hotelgex.es/desarrolladores/
- group: docs
  title: ''
  type: Documentation
  url: https://hotelgex.es/desarrolladores/
- group: commercial
  title: ''
  type: Pricing
  url: https://hotelgex.es/precios/
- group: company
  title: ''
  type: Partners
  url: https://hotelgex.es/partners/
- group: start
  title: ''
  type: Login
  url: https://app.hotelgex.es/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotelgex.es/politica-de-privacidad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotelgex.es/terminos-y-condiciones/
- group: operate
  title: ''
  type: Support
  url: https://hotelgex.es/contacto/
- group: company
  title: ''
  type: Blog
  url: https://hotelgex.es/recursos/
- group: operate
  title: ''
  type: PressReleases
  url: https://hotelgex.es/prensa/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hotelgex.es/politica-de-privacidad/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.hotelgex.es/mcp
  - status: 200
    url: https://hotelgex.es/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'HotelGEX (HOTELGEX TECHNOLOGIES, S.L., Castellón de la Plana) is a Spanish multi-hotel SaaS platform for independent hotels and hotel groups that works alongside an existing PMS or as the PMS itself, covering a commission-free booking engine, a distribution hub to OTAs, revenue intelligence with AI, guest journey and CRM, operations and F&B. For integrators it publishes a REST API v1 (setup, idempotent bookings, ARI) with per-hotel scoped keys and a partner sandbox, a Channex Open Channel connection, an open documentation MCP server, and the HotelGEX Agent Network: a public A2A registry and guest MCP through which AI agents book directly with member hotels such as Hotel Albades (Benicassim), the hotel this record was first harvested under from the A2A registry.'
image: https://hotelgex.es/wp-content/plugins/hotelgex-public-web-importer/assets/hotelgex-favicon-192.png
json_schemas:
- name: GetPingResponse
  property_count: 3
  slug: hotelgex-es-get-ping-response
- name: PutBookingsRefRequest
  property_count: 13
  slug: hotelgex-es-put-bookings-ref-request
jsonld:
- class_count: 3
  name: Hotelgex Es Context
  property_count: 16
  slug: hotelgex-es-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.hotelgex.es.
  name: HotelGEX MCP servers
  slug: hotelgex-mcp-servers
modified: '2026-12-23'
name: HotelGEX
nav: Providers
network: true
overview: 'HotelGEX is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including REST API v1, and 3 more. Tagged areas include Company, Hotels, Hospitality, Booking Engine, and Property Management.


  The HotelGEX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HotelGEX''s developer surface includes sandbox, authentication, documentation, pricing, support, engineering blog, and 28 more developer resources.'
plans:
- name: HotelGEX Plans Pricing
  plan_count: 2
  slug: hotelgex-es-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: HotelGEX Rate Limits
  slug: hotelgex-es-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: HotelGEX API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: hotelgex-es-rules
scopes:
- name: HotelGEX Scopes
  scope_count: 6
  slug: hotelgex-es-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 41.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HotelGEX Authentication
  slug: hotelgex-es-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: HotelGEX Domain Security
  slug: hotelgex-es-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: hotelgex-es-cancel-booking
  slug: hotelgex-es-cancel-booking
  url: https://artifacts.apis.io/hotelgex-es/skills/hotelgex-es-cancel-booking.md
- name: hotelgex-es-setup-apply
  slug: hotelgex-es-setup-apply
  url: https://artifacts.apis.io/hotelgex-es/skills/hotelgex-es-setup-apply.md
- name: hotelgex-es-sync-bookings
  slug: hotelgex-es-sync-bookings
  url: https://artifacts.apis.io/hotelgex-es/skills/hotelgex-es-sync-bookings.md
slug: hotelgex-es
tags:
- Company
- Hotels
- Hospitality
- Booking Engine
- Property Management
- Channel Manager
- A2A
- MCP
- Travel
website: https://hotelgex.es/
---
