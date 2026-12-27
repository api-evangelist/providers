---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Agoda Agentic Access
  operation_count: 13
  slug: agoda-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- description: The Cm API from Agoda — 13 operation(s) for cm.
  name: Agoda Cm API
  slug: agoda-cm-api
artifact_total: 14
asyncapis:
- description: ''
  name: Agoda Webhooks
  slug: agoda-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/agoda/agentic-access/agoda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agoda-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/agoda/hosts/agoda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agoda-hosts.yml
- group: build
  href: https://artifacts.apis.io/agoda/integrations/agoda-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agoda-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/agoda/rules/agoda-rules.yml
  title: ''
  type: Spectral
  url: rules/agoda-rules.yml
- group: design
  href: https://artifacts.apis.io/agoda/json-ld/agoda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agoda-context.jsonld
- group: design
  href: https://artifacts.apis.io/agoda/vocabulary/agoda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agoda-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agoda/asyncapi/agoda-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agoda-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agoda/data-model/agoda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agoda-data-model.yml
- group: auth
  href: https://artifacts.apis.io/agoda/authentication/agoda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agoda-authentication.yml
- group: design
  href: https://artifacts.apis.io/agoda/conformance/agoda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agoda-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/agoda-public
- group: auth
  href: https://artifacts.apis.io/agoda/well-known/agoda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agoda-security.txt
- group: auth
  href: https://artifacts.apis.io/agoda/well-known/agoda-agoda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agoda-agoda-security.txt
- group: agent
  href: https://artifacts.apis.io/agoda/well-known/agoda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agoda-well-known.yml
- group: other
  href: https://artifacts.apis.io/agoda/vendors/agoda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agoda-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.agoda.com/supply/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.agoda.com/supply/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.agoda.com/supply/docs/how-to-become-a-partner
- group: operate
  title: ''
  type: Support
  url: https://www.agoda.com/info/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.agoda.com/blog
- group: company
  title: ''
  type: Website
  url: https://agoda.com/
- group: auth
  href: https://artifacts.apis.io/agoda/security/agoda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agoda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agoda/security/agoda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agoda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agoda.com/
coverage:
  checked: '2026-09-22'
  detail: Developer docs return HTTP 429 Too Many Requests, indicating rate limiting without authentication.
  evidence:
  - status: 301
    url: https://developer.agoda.com/supply/docs
  reason: partner-login
  state: gated
created: '2026-09-22'
description: Agoda is a global online travel agency offering hotel, flight, and vacation rental bookings. The platform provides a wide range of accommodations across more than 2 million properties worldwide, featuring free cancellation, price comparison, and localized support. Agoda serves travelers with a multilingual interface, various payment options, and a focus on delivering convenient, affordable travel experiences.
image: https://www.agoda.com/favicon.ico
json_schemas:
- name: PostCmHotelcontractsResponse
  property_count: 3
  slug: agoda-post-cm-hotelcontracts-response
- name: PostCmHotelcontractssignResponse
  property_count: 3
  slug: agoda-post-cm-hotelcontractssign-response
- name: PostCmHotelproductsRequest
  property_count: 1
  slug: agoda-post-cm-hotelproducts-request
- name: PostCmHotelproductsResponse
  property_count: 3
  slug: agoda-post-cm-hotelproducts-response
- name: PostCmRateplansResponse
  property_count: 3
  slug: agoda-post-cm-rateplans-response
- name: PostCmRoomsResponse
  property_count: 3
  slug: agoda-post-cm-rooms-response
jsonld:
- class_count: 17
  name: Agoda Context
  property_count: 2
  slug: agoda-context
layout: provider
modified: '2026-09-22'
name: Agoda
nav: Providers
network: true
overview: 'Agoda is listed with 1 API on the [APIs.io](https://apis.io/) network: Cm API. Tagged areas include Company, Travel, Booking, Hotels, and Online.


  The Agoda catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agoda''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Agoda API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 2
  slug: agoda-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 32.7
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agoda/agoda-2026-10-11T093136.png
security:
- kind: authentication
  name: Agoda Authentication
  slug: agoda-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agoda Domain Security
  slug: agoda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agoda Vulnerability Disclosure
  slug: agoda-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: agoda
tags:
- Company
- Travel
- Booking
- Hotels
- Online
website: https://agoda.com/
---
