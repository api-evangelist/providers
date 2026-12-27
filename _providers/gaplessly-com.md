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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Gaplessly Agentic Access
  operation_count: 43
  slug: gaplessly-com-agentic-access
  summary_line: 43 operations · 26 acting
api_count: 1
apis:
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: One JSON-RPC endpoint (Model Context Protocol) an AI assistant uses to find free times at any Gaplessly business on a guest's behalf. No authentication. See the [MCP connector](/docs/mcp) page.
  name: Gaplessly Agent (MCP) API
  slug: gaplessly-com-agent-mcp-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: Read an appointments business's services, staff and appointments, and book, move or cancel appointments, with an API key. A key from a table-reservations organization gets `403 wrong_vertical`.
  name: Gaplessly Appointments engine API
  slug: gaplessly-com-appointments-engine-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: 'The token in a guest''s booking link is the whole credential: move or cancel the booking, answer the intake form, or message the venue. One set of endpoints serves both engines, because a link points a'
  name: Gaplessly Guest self-service API
  slug: gaplessly-com-guest-self-service-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: Read a venue's tables, service periods and reservations, and book, change or cancel reservations, with an API key. A key from an appointments organization gets `403 wrong_vertical`.
  name: Gaplessly Hospitality engine API
  slug: gaplessly-com-hospitality-engine-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: No authentication. Find free appointment times at a business and book one, the same calls its booking page at /book/{slug} makes.
  name: Gaplessly Public booking (appointments) API
  slug: gaplessly-com-public-booking-appointments-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: 'No authentication. Find free table times and book in two steps: hold a table, then confirm it with the guest''s details. An appointments business answers 404.'
  name: Gaplessly Public booking (hospitality) API
  slug: gaplessly-com-public-booking-hospitality-api
- baseURL: https://gaplessly.com
  baseurl_source: declared
  description: Read the organization, its clients and its free times with an API key. The same for both engines.
  name: Gaplessly Shared API
  slug: gaplessly-com-shared-api
artifact_total: 21
asyncapis:
- description: ''
  name: Gaplessly Com Webhooks
  slug: gaplessly-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gaplessly-com/capabilities/gaplessly-com-capability-edges.yml
  title: Gaplessly Business Capability Map
  type: CapabilityMap
  url: capabilities/gaplessly-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gaplessly-com/agentic-access/gaplessly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gaplessly-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gaplessly-com/rate-limits/gaplessly-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gaplessly-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gaplessly-com/plans/gaplessly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gaplessly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/rules/gaplessly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gaplessly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/json-ld/gaplessly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gaplessly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gaplessly-com/vocabulary/gaplessly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gaplessly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gaplessly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/asyncapi/gaplessly-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gaplessly-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/data-model/gaplessly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gaplessly-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/gaplessly-com/cli/gaplessly-com-cli.yml
  title: ''
  type: CLI
  url: cli/gaplessly-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/gaplessly-com/changelog/gaplessly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gaplessly-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/conventions/gaplessly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gaplessly-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/security/gaplessly-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gaplessly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/authentication/gaplessly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gaplessly-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gaplessly-com/lifecycle/gaplessly-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gaplessly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/lifecycle/gaplessly-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gaplessly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/errors/gaplessly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gaplessly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gaplessly-com/conformance/gaplessly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gaplessly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gaplessly-com/mcp/gaplessly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gaplessly-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/well-known/gaplessly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gaplessly-com-security.txt
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/well-known/gaplessly-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gaplessly-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/gaplessly-com/well-known/gaplessly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gaplessly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gaplessly-com/hosts/gaplessly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaplessly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gaplessly-com/vendors/gaplessly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gaplessly-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gaplessly.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://gaplessly.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gaplessly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gaplessly.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gaplessly.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.gaplessly.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://gaplessly.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://gaplessly.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://gaplessly.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gaplessly.com/features/floor-plan-room-setup
- group: docs
  title: ''
  type: APIReference
  url: https://gaplessly.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/security/gaplessly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gaplessly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gaplessly-com/security/gaplessly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaplessly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gaplessly.com/
created: '2026-11-09'
description: Gaplessly provides a booking system for restaurants, bars, salons, clinics and other service businesses. It offers free-to-start table reservations and appointments with zero commission and no cover fees. The platform includes a customizable brand experience, 3D floor plan visualisation, and integrations with Stripe for payments. It aims to simplify scheduling and improve customer engagement across multiple locations.
image: https://gaplessly.com/opengraph-image.jpg?opengraph-image.1lq2-53d2e95n.jpg
jsonld:
- class_count: 1
  name: Gaplessly Com Context
  property_count: 1
  slug: gaplessly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at gaplessly.com.
  name: Gaplessly MCP Server
  slug: gaplessly-com-mcp-yml
modified: '2026-11-09'
name: Gaplessly
nav: Providers
network: true
overview: 'Gaplessly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agent (MCP) API, Appointments engine API, Guest self-service API, and 4 more. Tagged areas include Company, Booking, Software-as-a-Service, Restaurant, and Scheduling.


  The Gaplessly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gaplessly''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: Gaplessly Plans Pricing
  plan_count: 6
  slug: gaplessly-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Gaplessly Rate Limits
  slug: gaplessly-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Gaplessly API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 7
  slug: gaplessly-com-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 57.6
    discoverability: 78.3
    operational_transparency: 71.4
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gaplessly-com/gaplessly-com-2026-12-08T211408.png
security:
- kind: authentication
  name: Gaplessly Authentication
  slug: gaplessly-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gaplessly Domain Security
  slug: gaplessly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gaplessly Vulnerability Disclosure
  slug: gaplessly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: gaplessly-com-book-appointment
  slug: gaplessly-com-book-appointment
  url: https://artifacts.apis.io/gaplessly-com/skills/gaplessly-com-book-appointment.md
- name: gaplessly-com-book-table
  slug: gaplessly-com-book-table
  url: https://artifacts.apis.io/gaplessly-com/skills/gaplessly-com-book-table.md
- name: gaplessly-com-guest-reschedule-and-intake
  slug: gaplessly-com-guest-reschedule-and-intake
  url: https://artifacts.apis.io/gaplessly-com/skills/gaplessly-com-guest-reschedule-and-intake.md
- name: gaplessly-com-make-reservation
  slug: gaplessly-com-make-reservation
  url: https://artifacts.apis.io/gaplessly-com/skills/gaplessly-com-make-reservation.md
slug: gaplessly-com
tags:
- Company
- Booking
- Software-as-a-Service
- Restaurant
- Scheduling
website: https://gaplessly.com/
---
