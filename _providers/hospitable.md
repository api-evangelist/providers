---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Hospitable Agentic Access
  operation_count: 13
  slug: hospitable-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- description: Hospitable v2 webhooks push near-real-time event notifications (reservation.created, reservation.changed, property.created/changed/deleted/merged, message.created, review.created) as JSON POST request
  name: Hospitable Webhooks API
  slug: hospitable-webhooks-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Nightly availability, pricing, and restrictions per property.
  name: Hospitable Calendar API
  slug: hospitable-calendar-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Channel listings (Airbnb, Vrbo, Booking.com, direct) mapped to a property.
  name: Hospitable Listings API
  slug: hospitable-listings-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Guest-host message threads per reservation.
  name: Hospitable Messages API
  slug: hospitable-messages-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Vacation rental properties connected to the account.
  name: Hospitable Properties API
  slug: hospitable-properties-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Bookings across all connected channels.
  name: Hospitable Reservations API
  slug: hospitable-reservations-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Guest reviews and host responses.
  name: Hospitable Reviews API
  slug: hospitable-reviews-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: The authenticated Hospitable user.
  name: Hospitable User API
  slug: hospitable-user-api
artifact_total: 34
asyncapis:
- description: ''
  name: Hospitable Webhooks
  slug: hospitable-webhooks
collections:
- collection_type: open
  name: Hospitable Public Calendar API
  slug: open-hospitable-calendar-api
- collection_type: open
  name: Hospitable Public Calendar Listings API
  slug: open-hospitable-listings-api
- collection_type: open
  name: Hospitable Public Calendar Messages API
  slug: open-hospitable-messages-api
- collection_type: open
  name: Hospitable Public Calendar Properties API
  slug: open-hospitable-properties-api
- collection_type: open
  name: Hospitable Public Calendar Reservations API
  slug: open-hospitable-reservations-api
- collection_type: open
  name: Hospitable Public Calendar User API
  slug: open-hospitable-user-api
- collection_type: open
  name: Hospitable Public API v2
  slug: open-hospitable
common:
- group: design
  href: https://artifacts.apis.io/hospitable/asyncapi/hospitable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hospitable-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/hospitable/changelog/hospitable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hospitable-changelog.yml
- group: design
  href: https://artifacts.apis.io/hospitable/conventions/hospitable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hospitable-conventions.yml
- group: design
  href: https://artifacts.apis.io/hospitable/lifecycle/hospitable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hospitable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hospitable/rules/hospitable-rules.yml
  title: ''
  type: Spectral
  url: rules/hospitable-rules.yml
- group: design
  href: https://artifacts.apis.io/hospitable/json-ld/hospitable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hospitable-context.jsonld
- group: design
  href: https://artifacts.apis.io/hospitable/vocabulary/hospitable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hospitable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hospitable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hospitable/data-model/hospitable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hospitable-data-model.yml
- group: design
  href: https://artifacts.apis.io/hospitable/errors/hospitable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hospitable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hospitable/conformance/hospitable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hospitable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hospitable/llms/hospitable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hospitable-llms.txt
- group: agent
  href: https://artifacts.apis.io/hospitable/mcp/hospitable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hospitable-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hospitable/well-known/hospitable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hospitable-well-known.yml
- group: other
  href: https://artifacts.apis.io/hospitable/hosts/hospitable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hospitable-hosts.yml
- group: build
  href: https://artifacts.apis.io/hospitable/integrations/hospitable-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hospitable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hospitable/vendors/hospitable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hospitable-vendors.yml
- group: build
  href: https://artifacts.apis.io/hospitable/packages/hospitable-packages.yml
  title: ''
  type: SDKs
  url: packages/hospitable-packages.yml
- group: build
  href: https://artifacts.apis.io/hospitable/packages/hospitable-packages.yml
  title: ''
  type: Packages
  url: packages/hospitable-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.hospitable.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://help.hospitable.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hospitable.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hospitable.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://hospitable.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://community.hospitable.com/member/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hospitable.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.hospitable.com/p/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://hospitable.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://hospitable.com/blog
- group: other
  href: https://artifacts.apis.io/hospitable/capabilities/hospitable-capability-edges.yml
  title: Hospitable Business Capability Map
  type: CapabilityMap
  url: capabilities/hospitable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hospitable/agentic-access/hospitable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hospitable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hospitable/security/hospitable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hospitable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hospitable/authentication/hospitable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hospitable-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hospitable
- group: company
  title: ''
  type: Website
  url: https://hospitable.com/
- group: commercial
  href: https://artifacts.apis.io/hospitable/plans/hospitable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hospitable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hospitable/rate-limits/hospitable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hospitable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hospitable/finops/hospitable-finops.yml
  title: ''
  type: FinOps
  url: finops/hospitable-finops.yml
coverage:
  checked: '2026-12-10'
  detail: API documentation is rendered as HTML with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 200
    url: https://developer.hospitable.com/docs/public-api-docs/k4ctofvqu0w8g-hospitable-api-v2
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: Hospitable (formerly Smartbnb) is a short-term and vacation rental automation platform for Airbnb, Vrbo, Booking.com, and direct-booking hosts and property managers. It centralizes multi-channel calendar syncing, AI-powered guest messaging in a unified inbox, cleaning and operations tasks, reviews, and a direct booking website. The Hospitable Public API v2 is a REST API at https://public.api.hospitable.com/v2 that lets hosts and vendors programmatically manage properties, channel listings, reservations, guest messaging, calendar availability and pricing, and reviews, authenticated with OAuth 2.0 (for vendors) or Personal Access Tokens (for personal use). v2 webhooks push reservation, property, message, and review events to a host's server.
finops:
- has_sources: true
  method: generated
  name: Hospitable Finops
  primary_unit: ''
  service_category: Vacation Rental Management Software
  slug: hospitable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hospitable.png
json_schemas:
- name: CalendarDay
  property_count: 7
  slug: hospitable-calendar-day
- name: Listing
  property_count: 6
  slug: hospitable-listing
- name: Message
  property_count: 7
  slug: hospitable-message
- name: Property
  property_count: 10
  slug: hospitable-property
- name: Reservation
  property_count: 11
  slug: hospitable-reservation
- name: Review
  property_count: 8
  slug: hospitable-review
- name: User
  property_count: 4
  slug: hospitable-user
jsonld:
- class_count: 9
  name: Hospitable Context
  property_count: 42
  slug: hospitable-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hospitable.com over HTTP.
  name: Hospitable MCP Server
  slug: hospitable
modified: '2026-10-06'
name: Hospitable
nav: Providers
network: true
overview: 'Hospitable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Calendar API, Listings API, Messages API, and 5 more. Tagged areas include Vacation Rentals, Short-Term Rental, Property Management, Airbnb, and Hospitality.


  The Hospitable catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hospitable''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: Hospitable Plans Pricing
  plan_count: 1
  slug: hospitable-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Hospitable Rate Limits
  slug: hospitable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hospitable API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: hospitable-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 65.7
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 56.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hospitable/hospitable-2026-07-25T221454.png
security:
- kind: authentication
  name: Hospitable Authentication
  slug: hospitable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hospitable Domain Security
  slug: hospitable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: hospitable-find-property
  slug: hospitable-find-property
  url: https://artifacts.apis.io/hospitable/skills/hospitable-find-property.md
- name: hospitable-messages-view-and-reply
  slug: hospitable-messages-view-and-reply
  url: https://artifacts.apis.io/hospitable/skills/hospitable-messages-view-and-reply.md
slug: hospitable
tags:
- Vacation Rentals
- Short-Term Rental
- Property Management
- Airbnb
- Hospitality
- Automation
website: https://hospitable.com/
---
