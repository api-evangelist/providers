---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 41.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.nowistay.com/public
  baseurl_source: declared
  description: 'REST API (OpenAPI 3.1) for the Nowistay vacation-rental PMS: properties, calendars and rates, bookings and payment requests, guests, cleaning and maintenance missions, conversations, private knowledge'
  name: Nowistay Public API
  slug: nowistay-public-api
- description: Official remote Model Context Protocol server (streamable HTTP, OAuth 2.0 with RFC 9728 protected-resource metadata) letting ChatGPT, Claude, Gemini, Grok and other MCP assistants read and act on Nowi
  name: Nowistay MCP Server
  slug: nowistay-mcp
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/nowistay-com/plans/nowistay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowistay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nowistay-com/rules/nowistay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nowistay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nowistay-com/json-ld/nowistay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nowistay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nowistay-com/vocabulary/nowistay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nowistay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nowistay-com/data-model/nowistay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nowistay-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nowistay-com/security/nowistay-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nowistay-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nowistay-com/errors/nowistay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nowistay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nowistay-com/conformance/nowistay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowistay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nowistay-com/llms/nowistay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowistay-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nowistay-com/well-known/nowistay-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowistay-com-security.txt
- group: auth
  href: https://artifacts.apis.io/nowistay-com/well-known/nowistay-com-nowistay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowistay-com-nowistay-security.txt
- group: agent
  href: https://artifacts.apis.io/nowistay-com/well-known/nowistay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowistay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowistay-com/hosts/nowistay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowistay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nowistay-com/vendors/nowistay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nowistay-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.nowistay.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nowistay.com/release-notes
- group: auth
  href: https://artifacts.apis.io/nowistay-com/security/nowistay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nowistay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nowistay-com/security/nowistay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowistay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nowistay.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.nowistay.com/public/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.nowistay.com/public/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nowistay.com/public/docs
- group: company
  title: ''
  type: Blog
  url: https://www.nowistay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nowistay.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nowistay.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nowistay.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nowistay.com/privacy
created: '2026-11-30'
description: Nowistay provides a vacation‑rental property management system (PMS) and channel manager that integrates with major booking platforms such as Airbnb, Booking.com, Vrbo, Expedia and Agoda. Its AI‑powered co‑host automates guest communications, pricing, direct‑booking website creation, and team coordination, helping property managers of 10‑100+ units streamline operations, increase revenue, and improve guest satisfaction. Developers get an OAuth-secured public REST API with an OpenAPI contract, booking webhooks, an llms.txt index, and an official remote MCP server listed in the MCP Registry.
image: https://www.nowistay.com/images/og/home-en.jpg?v=a2c43f8c
json_schemas:
- name: PublicBookingCreate
  property_count: 22
  slug: nowistay-com-public-booking-create
- name: PublicBookingDetail
  property_count: 22
  slug: nowistay-com-public-booking-detail
- name: PublicBookingPatch
  property_count: 27
  slug: nowistay-com-public-booking-patch
- name: PublicMission
  property_count: 19
  slug: nowistay-com-public-mission
- name: PublicPropertyDetail
  property_count: 26
  slug: nowistay-com-public-property-detail
- name: PublicPropertyPatch
  property_count: 23
  slug: nowistay-com-public-property-patch
jsonld:
- class_count: 98
  name: Nowistay Com Context
  property_count: 300
  slug: nowistay-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nowistay.com over streamable HTTP requiring OAuth.
  name: Nowistay MCP Server
  slug: nowistay-mcp-server
modified: '2026-12-06'
name: Nowistay
nav: Providers
network: true
overview: 'Nowistay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Vacation Rental Software, Channel Manager, AI Guest Messaging, Direct Booking, and Dynamic Pricing.


  The Nowistay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nowistay''s developer surface includes changelog, documentation, API reference, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Nowistay Plans Pricing
  plan_count: 6
  slug: nowistay-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Nowistay API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 7
  slug: nowistay-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nowistay Domain Security
  slug: nowistay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nowistay Vulnerability Disclosure
  slug: nowistay-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nowistay-com
tags:
- Vacation Rental Software
- Channel Manager
- AI Guest Messaging
- Direct Booking
- Dynamic Pricing
- Smart Locks
website: https://www.nowistay.com
---
