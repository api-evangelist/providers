---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Book a CONFIRMED slot at a local business in two calls: check availability, then create the booking.'
  name: G-Guest Booking API
  slug: g-guest-booking-api
- description: 'G-Guest API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: G-Guest API
  slug: g-guest-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/g-guest-app/capabilities/g-guest-app-capability-edges.yml
  title: G-Guest Business Capability Map
  type: CapabilityMap
  url: capabilities/g-guest-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/rules/g-guest-app-rules.yml
  title: ''
  type: Spectral
  url: rules/g-guest-app-rules.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/json-ld/g-guest-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/g-guest-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/g-guest-app/vocabulary/g-guest-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/g-guest-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/g-guest-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/data-model/g-guest-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/g-guest-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/conventions/g-guest-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/g-guest-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/conventions/g-guest-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/g-guest-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/g-guest-app/conformance/g-guest-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/g-guest-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/g-guest-app/llms/g-guest-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g-guest-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/g-guest-app/mcp/g-guest-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/g-guest-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/g-guest-app/hosts/g-guest-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g-guest-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/g-guest-app/vendors/g-guest-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g-guest-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://g-guest.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://g-guest.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://g-guest.app/developers
- group: auth
  href: https://artifacts.apis.io/g-guest-app/security/g-guest-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g-guest-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://g-guest.app/
created: '2026-11-09'
description: G-Guest is a booking system for restaurants, salons and studios, offering direct bookings on your own page, a waitlist that refills cancellations, real visit history, reviews and returns. It is AI readable and AI bookable, priced at €49 per month flat with no commission, targeting small businesses seeking a guest layer without marketplace fees.
image: https://g-guest.app/api/gguest/og?v=default
json_schemas:
- name: PostApiCalV1DemoAvailabilityRequest
  property_count: 4
  slug: g-guest-app-post-api-cal-v1-demo-availability-request
- name: PostApiCalV1DemoAvailabilityResponse
  property_count: 6
  slug: g-guest-app-post-api-cal-v1-demo-availability-response
- name: PostApiCalV1SlugBookingsRequest
  property_count: 7
  slug: g-guest-app-post-api-cal-v1-slug-bookings-request
- name: PostApiCalV1SlugBookingsResponse
  property_count: 6
  slug: g-guest-app-post-api-cal-v1-slug-bookings-response
- name: PostApiMcpRequest
  property_count: 4
  slug: g-guest-app-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 6
  slug: g-guest-app-post-api-mcp-response
jsonld:
- class_count: 8
  name: G Guest App Context
  property_count: 20
  slug: g-guest-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at g-guest.app.
  name: G-Guest MCP Server
  slug: g-guest-app-mcp-yml
modified: '2026-11-09'
name: G-Guest
nav: Providers
network: true
overview: 'G-Guest is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Software-as-a-Service, Small Business, and Hospitality.


  The G-Guest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  G-Guest''s developer surface includes API reference and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: G-Guest API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: g-guest-app-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/g-guest-app/g-guest-app-2026-12-08T211208.png
security:
- kind: domain-security
  name: G-Guest Domain Security
  slug: g-guest-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: g-guest-app
tags:
- Booking
- Software-as-a-Service
- Small Business
- Hospitality
website: https://g-guest.app/
---
