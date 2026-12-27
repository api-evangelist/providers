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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: iQuota Agentic Access
  operation_count: 20
  slug: iquota-io-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server, open without authentication, that lets AI assistants search live availability and prices of opted-in independent properties, read property details, re-check a rate a
  name: iQuota MCP Server
  slug: iquota-mcp-server
- description: Agent-to-agent JSON-RPC service exposing the same hotel search and booking skills as the MCP server, described by an A2A agent card, with no authentication.
  name: iQuota A2A Agent
  slug: iquota-a2a-agent
- baseURL: https://iquota.io
  baseurl_source: declared
  description: The API de venta API from iQuota, for api de venta.
  name: iQuota API de venta API
  slug: iquota-io-api-de-venta-api
- baseURL: https://iquota.io
  baseurl_source: declared
  description: The Barometro API from iQuota, for barometro.
  name: iQuota Barometro API
  slug: iquota-io-barometro-api
- baseURL: https://iquota.io
  baseurl_source: declared
  description: The En API from iQuota, for en.
  name: iQuota En API
  slug: iquota-io-en-api
- baseURL: https://iquota.io
  baseurl_source: declared
  description: The OpenTravel (OTA XML) API from iQuota, for opentravel (ota xml).
  name: iQuota OpenTravel (OTA XML) API
  slug: iquota-io-opentravel-ota-xml-api
artifact_total: 24
asyncapis:
- description: ''
  name: Iquota Io Webhooks Catalog
  slug: iquota-io-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/iquota-io/agentic-access/iquota-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iquota-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/iquota-io/plans/iquota-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iquota-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/rules/iquota-io-rules.yml
  title: ''
  type: Spectral
  url: rules/iquota-io-rules.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/json-ld/iquota-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iquota-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/iquota-io/vocabulary/iquota-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iquota-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/iquota-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/asyncapi/iquota-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/iquota-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/data-model/iquota-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iquota-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/conventions/iquota-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/iquota-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/conventions/iquota-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iquota-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/iquota-io/sandbox/iquota-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/iquota-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/security/iquota-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/iquota-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/authentication/iquota-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iquota-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/scopes/iquota-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/iquota-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/lifecycle/iquota-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iquota-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/errors/iquota-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iquota-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iquota-io/conformance/iquota-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iquota-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/iquota-io/overlays/iquota-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iquota-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/iquota-io/llms/iquota-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iquota-io-llms.txt
- group: other
  href: https://artifacts.apis.io/iquota-io/a2a/iquota-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iquota-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/iquota-io/mcp/iquota-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/iquota-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/iquota-io/mcp/iquota-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iquota-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/well-known/iquota-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iquota-io-security.txt
- group: agent
  href: https://artifacts.apis.io/iquota-io/well-known/iquota-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iquota-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/iquota-io/hosts/iquota-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iquota-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/iquota-io/integrations/iquota-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/iquota-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/iquota-io/vendors/iquota-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iquota-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/iquota-io/packages/iquota-io-packages.yml
  title: ''
  type: SDKs
  url: packages/iquota-io-packages.yml
- group: build
  href: https://artifacts.apis.io/iquota-io/packages/iquota-io-packages.yml
  title: ''
  type: Packages
  url: packages/iquota-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/security/iquota-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iquota-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iquota-io/security/iquota-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iquota-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iquota.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://iquota.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://iquota.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://iquota.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://iquota.io/ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iquota
- group: build
  title: ''
  type: Postman
  url: https://iquota.io/developers/postman.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iquota.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iquota.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://iquota.io/join
- group: operate
  title: ''
  type: Support
  url: https://iquota.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://iquota.io/#pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iquotaio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@iquota
- group: company
  title: ''
  type: Blog
  url: https://iquota.io/guides-for-hotels
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://iquota.io/privacy
created: '2026-12-23'
description: iQuota (operated by MVPT LABS IIDEAS SL, Spain) publishes independent hotels, apartments and villas on AI assistants. A property uploads its own contract and iQuota turns it into an AI booking agent with official rates and availability, published to ChatGPT, Claude, Grok, Gemini and other assistants over a public, unauthenticated MCP server and an A2A agent; guests book in the conversation and pay at the property with no commission. Travel agencies, bed banks and tour operators connect through a REST Sales API (search, re-quote, idempotent booking, cancellation, ARI cache and signed webhooks) or an OpenTravel OTA XML endpoint, using a self-serve sandbox key and a live key on request.
image: https://iquota.io/static/icon-512.png
json_schemas:
- name: AvailabilityIn
  property_count: 9
  slug: iquota-io-availability-in
- name: BookingIn
  property_count: 5
  slug: iquota-io-booking-in
- name: QuoteIn
  property_count: 1
  slug: iquota-io-quote-in
- name: WebhookIn
  property_count: 2
  slug: iquota-io-webhook-in
jsonld:
- class_count: 9
  name: Iquota Io Context
  property_count: 30
  slug: iquota-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at iquota.io over streamable HTTP; 6 tools listed.
  name: iQuota MCP Server
  slug: io-iquota-hotels
modified: '2026-12-23'
name: iQuota
nav: Providers
network: true
overview: 'iQuota publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API de venta API, Barometro API, En API, and 3 more. Tagged areas include Hotel Distribution, AI Booking, Direct Booking, Travel, and MCP.


  The iQuota catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  iQuota''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, support, pricing, and 40 more developer resources.'
plans:
- name: iQuota Plans Pricing
  plan_count: 2
  slug: iquota-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: iQuota Rate Limits
  slug: iquota-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: iQuota API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 2
  slug: iquota-io-rules
scopes:
- name: iQuota Scopes
  scope_count: 1
  slug: iquota-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.65
      facet: regulatory
      mean: 15.1
      score: 46.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: iQuota Authentication
  slug: iquota-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: iQuota Domain Security
  slug: iquota-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: iQuota Vulnerability Disclosure
  slug: iquota-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: cancel-booking
  slug: iquota-io-cancel-booking
  url: https://artifacts.apis.io/iquota-io/skills/iquota-io-cancel-booking.md
- name: search-and-book-hotel
  slug: iquota-io-search-and-book-hotel
  url: https://artifacts.apis.io/iquota-io/skills/iquota-io-search-and-book-hotel.md
- name: sync-ari-and-webhooks
  slug: iquota-io-sync-ari-and-webhooks
  url: https://artifacts.apis.io/iquota-io/skills/iquota-io-sync-ari-and-webhooks.md
slug: iquota-io
tags:
- Hotel Distribution
- AI Booking
- Direct Booking
- Travel
- MCP
- A2A
- Open Travel
- Hospitality
website: https://iquota.io/
---
