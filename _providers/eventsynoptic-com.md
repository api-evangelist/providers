---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API and MCP server for Event Synoptic.
  name: Event Synoptic API
  slug: event-synoptic-api
- baseURL: https://go.eventsynoptic.com
  baseurl_source: declared
  conformant_ops: 6
  description: 'Event Synoptic API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Event Synoptic API
  slug: eventsynoptic-com-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/eventsynoptic-com/rules/eventsynoptic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eventsynoptic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eventsynoptic-com/json-ld/eventsynoptic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eventsynoptic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eventsynoptic-com/vocabulary/eventsynoptic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eventsynoptic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eventsynoptic-com/data-model/eventsynoptic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventsynoptic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eventsynoptic-com/conformance/eventsynoptic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventsynoptic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eventsynoptic-com/llms/eventsynoptic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventsynoptic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/eventsynoptic-com/mcp/eventsynoptic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eventsynoptic-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/eventsynoptic-com/hosts/eventsynoptic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eventsynoptic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eventsynoptic-com/vendors/eventsynoptic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eventsynoptic-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://eventsynoptic.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eventsynoptic.com/developers
- group: auth
  href: https://artifacts.apis.io/eventsynoptic-com/security/eventsynoptic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventsynoptic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventsynoptic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventsynoptic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventsynoptic.com/privacy
- group: commercial
  href: https://artifacts.apis.io/eventsynoptic-com/terms/eventsynoptic-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventsynoptic-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventsynoptic-com/privacy/eventsynoptic-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventsynoptic-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventsynoptic-com/eligibility/eventsynoptic-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventsynoptic-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventsynoptic-com/ai-preferences/eventsynoptic-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventsynoptic-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventsynoptic-com/data-license/eventsynoptic-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventsynoptic-com-data-license.yml
created: '2026-11-07'
description: Event Synoptic is a Los Angeles‑focused event discovery platform that aggregates publicly available event listings from official ticketing platforms, venues and cultural institutions. It de‑duplicates data, adds categories, ratings and price comparisons, and provides real‑time updates via a public API and MCP server. The service offers a web UI, Telegram bot, and AI concierge, and does not sell tickets itself.
json_schemas:
- name: GetApiV1EventsResponse
  property_count: 10
  slug: eventsynoptic-com-get-api-v1-events-response
- name: GetApiV1KidPlacesResponse
  property_count: 1
  slug: eventsynoptic-com-get-api-v1-kid-places-response
- name: GetApiV1MetaResponse
  property_count: 3
  slug: eventsynoptic-com-get-api-v1-meta-response
- name: GetApiV1MuseumsResponse
  property_count: 1
  slug: eventsynoptic-com-get-api-v1-museums-response
- name: GetApiV1TonightResponse
  property_count: 1
  slug: eventsynoptic-com-get-api-v1-tonight-response
- name: GetApiV1VenuesResponse
  property_count: 1
  slug: eventsynoptic-com-get-api-v1-venues-response
jsonld:
- class_count: 6
  name: Eventsynoptic Com Context
  property_count: 12
  slug: eventsynoptic-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at eventsynoptic.com.
  name: Event Synoptic MCP Server
  slug: eventsynoptic-com-mcp-yml
modified: '2026-11-07'
name: Event Synoptic
nav: Providers
network: true
overview: 'Event Synoptic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Calendar, Los Angeles, Entertainment, and Ticketing.


  The Event Synoptic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Event Synoptic Plans Pricing
  plan_count: 0
  slug: eventsynoptic-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Event Synoptic Rate Limits
  slug: eventsynoptic-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Event Synoptic API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: eventsynoptic-com-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 34
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 9.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
- kind: authentication
  name: Event Synoptic Authentication
  slug: eventsynoptic-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Event Synoptic Domain Security
  slug: eventsynoptic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eventsynoptic-com
tags:
- Event
- Calendar
- Los Angeles
- Entertainment
- Ticketing
website: https://eventsynoptic.com/
---
