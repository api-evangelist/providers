---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.offday.io/api/v1/partner
  baseurl_source: declared
  description: 'Feeds the OffDay experiences catalogue into travel platforms, OTAs, channel managers and agents: sync products with categories, tags and inventory type, check live availability and vacancies, price an'
  name: OffDay Partner API
  slug: offday-partner-api
- description: 'Public, read-only remote MCP server (Streamable HTTP, no sign-in) over the Offday Places travel guide: search places by name, find places near a point, list the best places in a country or town, brows'
  name: Offday Places MCP Server
  slug: offday-places-mcp
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/offday-io/integrations/offday-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/offday-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/offday-io/rate-limits/offday-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offday-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/offday-io/rules/offday-io-rules.yml
  title: ''
  type: Spectral
  url: rules/offday-io-rules.yml
- group: design
  href: https://artifacts.apis.io/offday-io/json-ld/offday-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/offday-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/offday-io/vocabulary/offday-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/offday-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/offday-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/offday-io/data-model/offday-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/offday-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/offday-io/changelog/offday-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/offday-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/offday-io/conventions/offday-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/offday-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/offday-io/conventions/offday-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/offday-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/offday-io/sandbox/offday-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/offday-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/offday-io/authentication/offday-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offday-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/offday-io/lifecycle/offday-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/offday-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/offday-io/errors/offday-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/offday-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/offday-io/conformance/offday-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offday-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/offday-io/llms/offday-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offday-io-llms.txt
- group: build
  href: https://artifacts.apis.io/offday-io/mcp/offday-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/offday-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/offday-io/mcp/offday-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/offday-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/offday-io/well-known/offday-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offday-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/offday-io/hosts/offday-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/offday-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/offday-io/security/offday-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offday-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offday.io/
- group: docs
  title: ''
  type: Documentation
  url: https://offday.io/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://offday.io/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offday.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offday.io/privacy
created: '2026-12-25'
description: OffDay (OFFDAY Technologies, Inc.) runs offday.io, a marketplace for bookable local experiences, shows, tickets and weekend stays with a trip planner that books every piece of an itinerary, plus Offday Places (places.offday.io), an open-data travel guide to sights, museums, parks and beaches town by town. Developers can resell the experience catalogue through the OffDay Partner API (products, live availability, quotes, hold-then-confirm bookings, cancellations and vouchers, with test and live keys), and AI assistants can query the travel guide through a public, read-only remote MCP server.
image: https://places.offday.io/icons/192
json_schemas:
- name: GetBookingsIdResponse
  property_count: 4
  slug: offday-io-get-bookings-id-response
- name: GetBookingsResponse
  property_count: 1
  slug: offday-io-get-bookings-response
- name: PostBookingsIdCancelResponse
  property_count: 2
  slug: offday-io-post-bookings-id-cancel-response
- name: PostBookingsIdConfirmResponse
  property_count: 3
  slug: offday-io-post-bookings-id-confirm-response
- name: PostBookingsRequest
  property_count: 2
  slug: offday-io-post-bookings-request
- name: PostBookingsResponse
  property_count: 3
  slug: offday-io-post-bookings-response
jsonld:
- class_count: 10
  name: Offday Io Context
  property_count: 15
  slug: offday-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at places.offday.io over streamable HTTP; 5 tools listed.
  name: Offday Places MCP server
  slug: io-offday-places
- description: ''
  name: OffDay MCP Server
  slug: server-card
modified: '2026-12-25'
name: OffDay
nav: Providers
network: true
overview: 'OffDay is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Partner API, and 1 more. Tagged areas include Company, Travel, Experience, Booking, and Tours and Activities.


  The OffDay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OffDay''s developer surface includes changelog, sandbox, authentication, documentation, and 22 more developer resources.'
plans:
- name: OffDay Plans Pricing
  plan_count: 0
  slug: offday-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: OffDay Rate Limits
  slug: offday-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: OffDay API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: offday-io-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 37.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OffDay Authentication
  slug: offday-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OffDay Domain Security
  slug: offday-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: offday-io-book-an-experience
  slug: offday-io-book-an-experience
  url: https://artifacts.apis.io/offday-io/skills/offday-io-book-an-experience.md
- name: offday-io-cancel-a-booking
  slug: offday-io-cancel-a-booking
  url: https://artifacts.apis.io/offday-io/skills/offday-io-cancel-a-booking.md
- name: offday-io-sync-the-catalogue
  slug: offday-io-sync-the-catalogue
  url: https://artifacts.apis.io/offday-io/skills/offday-io-sync-the-catalogue.md
slug: offday-io
tags:
- Company
- Travel
- Experience
- Booking
- Tours and Activities
- Travel Guide
- MCP
- Marketplace
website: https://offday.io/
---
