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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: XP Agentic Access
  operation_count: 31
  slug: xp-tickets-agentic-access
  summary_line: 31 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Account balance
  name: XP Balance API
  slug: xp-tickets-balance-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Place, list, and inspect bids on Request-for-Bids
  name: XP Bids API
  slug: xp-tickets-bids-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Event discovery
  name: XP Events API
  slug: xp-tickets-events-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Liveness check
  name: XP Health API
  slug: xp-tickets-health-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Push and manage your ticket inventory on XP
  name: XP Listings API
  slug: xp-tickets-listings-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Performer discovery
  name: XP Performers API
  slug: xp-tickets-performers-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Open RFBs available for bidding
  name: XP Request For Bids API
  slug: xp-tickets-request-for-bids-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: The ticket price matrix for an event
  name: XP Tickets API
  slug: xp-tickets-tickets-api
- baseURL: https://api.xp.tickets
  baseurl_source: declared
  description: Venue discovery
  name: XP Venues API
  slug: xp-tickets-venues-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/xp-tickets/capabilities/xp-tickets-capability-edges.yml
  title: XP Business Capability Map
  type: CapabilityMap
  url: capabilities/xp-tickets-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xp-tickets/agentic-access/xp-tickets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xp-tickets-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xp-tickets/rules/xp-tickets-rules.yml
  title: ''
  type: Spectral
  url: rules/xp-tickets-rules.yml
- group: design
  href: https://artifacts.apis.io/xp-tickets/json-ld/xp-tickets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xp-tickets-context.jsonld
- group: design
  href: https://artifacts.apis.io/xp-tickets/vocabulary/xp-tickets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xp-tickets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xp-tickets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xp-tickets/data-model/xp-tickets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xp-tickets-data-model.yml
- group: design
  href: https://artifacts.apis.io/xp-tickets/errors/xp-tickets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xp-tickets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xp-tickets/conformance/xp-tickets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xp-tickets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xp-tickets/well-known/xp-tickets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xp-tickets-well-known.yml
- group: other
  href: https://artifacts.apis.io/xp-tickets/hosts/xp-tickets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xp-tickets-hosts.yml
- group: other
  href: https://artifacts.apis.io/xp-tickets/vendors/xp-tickets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xp-tickets-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.xp.tickets/
- group: auth
  href: https://artifacts.apis.io/xp-tickets/authentication/xp-tickets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xp-tickets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xp-tickets/security/xp-tickets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xp-tickets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xp.tickets/
- group: company
  title: ''
  type: Blog
  url: https://blog.xp.tickets/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xp.tickets/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xp.tickets/user-agreement
created: '2026-11-28'
description: XP is a ticket marketplace that empowers fans to buy and sell concert, sports, and event tickets on their own terms. The platform offers transparent pricing, flexible selling options, and a community‑focused experience. XP aims to make ticketing simpler, fairer, and more secure, giving users control over their transactions while providing a wide selection of events across music, sports, comedy, and theater.
image: https://cdn.xp.tickets/xp-cms/Share-Image-6%20%281%29.png
json_schemas:
- name: Event
  property_count: 8
  slug: xp-tickets-event
- name: ListingCreateRequest
  property_count: 11
  slug: xp-tickets-listing-create-request
- name: Listing
  property_count: 19
  slug: xp-tickets-listing
- name: RequestForBids
  property_count: 21
  slug: xp-tickets-request-for-bids
- name: TicketPriceMatrix
  property_count: 8
  slug: xp-tickets-ticket-price-matrix
- name: Venue
  property_count: 6
  slug: xp-tickets-venue
jsonld:
- class_count: 34
  name: Xp Tickets Context
  property_count: 99
  slug: xp-tickets-context
layout: provider
modified: '2026-11-28'
name: XP
nav: Providers
network: true
overview: 'XP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Balance API, Bids API, Events API, and 6 more. Tagged areas include Ticketing, Marketplace, Event, Fans, and Transparency.


  The XP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XP''s developer surface includes documentation, authentication, engineering blog, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: XP API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 11
  slug: xp-tickets-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.92
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 15.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XP Authentication
  slug: xp-tickets-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: XP Domain Security
  slug: xp-tickets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: xp-tickets-create-and-list-listings
  slug: xp-tickets-create-and-list-listings
  url: https://artifacts.apis.io/xp-tickets/skills/xp-tickets-create-and-list-listings.md
- name: xp-tickets-create-and-raise-bid
  slug: xp-tickets-create-and-raise-bid
  url: https://artifacts.apis.io/xp-tickets/skills/xp-tickets-create-and-raise-bid.md
- name: xp-tickets-events-retrieve
  slug: xp-tickets-events-retrieve
  url: https://artifacts.apis.io/xp-tickets/skills/xp-tickets-events-retrieve.md
- name: xp-tickets-request-for-bids-process
  slug: xp-tickets-request-for-bids-process
  url: https://artifacts.apis.io/xp-tickets/skills/xp-tickets-request-for-bids-process.md
slug: xp-tickets
tags:
- Ticketing
- Marketplace
- Event
- Fans
- Transparency
website: https://xp.tickets/
---
