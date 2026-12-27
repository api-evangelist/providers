---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Fleetwire Agentic Access
  operation_count: 36
  slug: fleetwire-agentic-access
  summary_line: 36 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Account API from Fleetwire, for account.
  name: Fleetwire Account API
  slug: fleetwire-account-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Bookings API from Fleetwire, for bookings.
  name: Fleetwire Bookings API
  slug: fleetwire-bookings-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Catalog API from Fleetwire, for catalog.
  name: Fleetwire Catalog API
  slug: fleetwire-catalog-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Customers API from Fleetwire, for customers.
  name: Fleetwire Customers API
  slug: fleetwire-customers-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Listings API from Fleetwire, for listings.
  name: Fleetwire Listings API
  slug: fleetwire-listings-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: Tolls, violations and fees you send, and changes to them.
  name: 'Fleetwire Partner API: Charges API'
  slug: fleetwire-partner-api-charges-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The rental companies that turned your integration on.
  name: 'Fleetwire Partner API: Companies API'
  slug: fleetwire-partner-api-companies-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: Plates to watch, and which rental had a car at a given time.
  name: 'Fleetwire Partner API: Vehicles and rentals API'
  slug: fleetwire-partner-api-vehicles-and-rentals-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: Tolls, violations and fees you send, and changes to them.
  name: Fleetwire Partner API Charges API
  slug: fleetwire-partnerapicharges-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The rental companies that turned your integration on.
  name: Fleetwire Partner API Companies API
  slug: fleetwire-partnerapicompanies-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: Plates to watch, and which rental had a car at a given time.
  name: Fleetwire Partner API Vehicles And Rentals API
  slug: fleetwire-partnerapivehiclesandrentals-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Quotes API from Fleetwire, for quotes.
  name: Fleetwire Quotes API
  slug: fleetwire-quotes-api
- baseURL: https://api.fleetwire.io/api
  baseurl_source: declared
  description: The Webhooks API from Fleetwire, for webhooks.
  name: Fleetwire Webhooks API
  slug: fleetwire-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Fleetwire Webhooks
  slug: fleetwire-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fleetwire/capabilities/fleetwire-capability-edges.yml
  title: Fleetwire Business Capability Map
  type: CapabilityMap
  url: capabilities/fleetwire-capability-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetwire.io/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/fleetwire/agentic-access/fleetwire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetwire-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fleetwire/plans/fleetwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetwire-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/rules/fleetwire-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetwire-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/json-ld/fleetwire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetwire-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetwire/vocabulary/fleetwire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetwire-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fleetwire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/asyncapi/fleetwire-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fleetwire-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/data-model/fleetwire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetwire-data-model.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/errors/fleetwire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fleetwire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fleetwire/conformance/fleetwire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetwire-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fleetwire/llms/fleetwire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetwire-llms.txt
- group: agent
  href: https://artifacts.apis.io/fleetwire/mcp/fleetwire-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fleetwire-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fleetwire/well-known/fleetwire-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetwire-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/fleetwire/well-known/fleetwire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fleetwire-well-known.yml
- group: other
  href: https://artifacts.apis.io/fleetwire/hosts/fleetwire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetwire-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetwire/vendors/fleetwire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetwire-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.fleetwire.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fleetwire.io/en/
- group: auth
  title: ''
  type: Security
  url: https://app.fleetwire.io/settings/security/api-tokens
- group: start
  title: ''
  type: Login
  url: https://tenant.fleetwire.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://roadmap.fleetwire.io/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleetwire
- group: auth
  href: https://artifacts.apis.io/fleetwire/authentication/fleetwire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetwire-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fleetwire/security/fleetwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetwire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetwire.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fleetwire.io/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fleetwire.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fleetwire.io/overview
- group: company
  title: ''
  type: Blog
  url: https://fleetwire.io/blog
- group: operate
  title: ''
  type: Status
  url: https://status.fleetwire.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetwire.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://fleetwire.io/pricing
created: '2026-12-04'
description: Fleetwire provides a cloud‑based booking platform for independent rental operators of cars, RVs, boats, trailers, and golf carts. Their API (v2) enables reading and managing listings, availability, bookings, customers, and supports signed webhooks for real‑time updates. The service includes token‑based authentication, rate limits, and detailed error handling, allowing partners to integrate fleet management into their own systems.
image: https://fleetwire.io/wp-content/uploads/2026/07/og-home.webp
json_schemas:
- name: Bookings_deleteBookingsBIdChargesChargeId_Response_200
  property_count: 13
  slug: fleetwire-bookings-delete-bookings-bid-charges-charge-id-response-200
- name: Bookings_postBookingsBIdCharges_Response_200
  property_count: 13
  slug: fleetwire-bookings-post-bookings-bid-charges-response-200
- name: Customers_getCustomersId_Response_200
  property_count: 15
  slug: fleetwire-customers-get-customers-id-response-200
- name: Customers_postCustomers_Response_201
  property_count: 15
  slug: fleetwire-customers-post-customers-response-201
- name: Customers_putCustomersId_Response_200
  property_count: 15
  slug: fleetwire-customers-put-customers-id-response-200
- name: PartnerChargeInput
  property_count: 17
  slug: fleetwire-partner-charge-input
- name: PartnerChargeUpdate
  property_count: 3
  slug: fleetwire-partner-charge-update
- name: PartnerCompany
  property_count: 3
  slug: fleetwire-partner-company
- name: PartnerPageMeta
  property_count: 2
  slug: fleetwire-partner-page-meta
- name: PartnerRental
  property_count: 9
  slug: fleetwire-partner-rental
- name: PartnerVehicle
  property_count: 9
  slug: fleetwire-partner-vehicle
jsonld:
- class_count: 120
  name: Fleetwire Context
  property_count: 147
  slug: fleetwire-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.fleetwire.io.
  name: Fleetwire MCP Server
  slug: fleetwire-mcp-yml
modified: '2026-12-04'
name: Fleetwire
nav: Providers
network: true
overview: 'Fleetwire publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Bookings API, Catalog API, and 10 more. Tagged areas include Company, Booking, Rentals, Fleet Management, and Software-as-a-Service.


  The Fleetwire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fleetwire''s developer surface includes support, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 27 more developer resources.'
plans:
- name: Fleetwire Plans Pricing
  plan_count: 3
  slug: fleetwire-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fleetwire API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: fleetwire-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/fleetwire/fleetwire-2026-12-08T205851.png
security:
- kind: authentication
  name: Fleetwire Authentication
  slug: fleetwire-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fleetwire Domain Security
  slug: fleetwire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: fleetwire-add-charge-to-booking
  slug: fleetwire-add-charge-to-booking
  url: https://artifacts.apis.io/fleetwire/skills/fleetwire-add-charge-to-booking.md
- name: fleetwire-manage-listing-availability
  slug: fleetwire-manage-listing-availability
  url: https://artifacts.apis.io/fleetwire/skills/fleetwire-manage-listing-availability.md
- name: fleetwire-partner-send-and-get-charge
  slug: fleetwire-partner-send-and-get-charge
  url: https://artifacts.apis.io/fleetwire/skills/fleetwire-partner-send-and-get-charge.md
- name: fleetwire-webhook-management
  slug: fleetwire-webhook-management
  url: https://artifacts.apis.io/fleetwire/skills/fleetwire-webhook-management.md
slug: fleetwire
tags:
- Company
- Booking
- Rentals
- Fleet Management
- Software-as-a-Service
website: https://fleetwire.io
---
