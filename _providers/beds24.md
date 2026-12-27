---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Beds24 Agentic Access
  operation_count: 23
  slug: beds24-agentic-access
  summary_line: 23 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Account-level information, sub-accounts, and users.
  name: Beds24 Accounts API
  slug: beds24-accounts-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Refresh and access token management and diagnostics.
  name: Beds24 Authentication API
  slug: beds24-authentication-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Read, create, and modify reservations across all channels.
  name: Beds24 Bookings API
  slug: beds24-bookings-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: OTA channel connection and mapping management.
  name: Beds24 Channels API
  slug: beds24-channels-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Per-day availability calendar, availability status, and fixed prices.
  name: Beds24 Inventory API
  slug: beds24-inventory-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Invoice items, charges, and payments attached to bookings.
  name: Beds24 Invoices API
  slug: beds24-invoices-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Guest and channel messages attached to bookings.
  name: Beds24 Messages API
  slug: beds24-messages-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Property and room configuration and bookable offers.
  name: Beds24 Properties API
  slug: beds24-properties-api
artifact_total: 48
collections:
- collection_type: open
  name: Beds24 API V2 Accounts API
  slug: open-beds24-accounts-api
- collection_type: open
  name: Beds24 API V2 Accounts Authentication API
  slug: open-beds24-authentication-api
- collection_type: open
  name: Beds24 API V2 Accounts Bookings API
  slug: open-beds24-bookings-api
- collection_type: open
  name: Beds24 API V2 Accounts Channels API
  slug: open-beds24-channels-api
- collection_type: open
  name: Beds24 API V2 Accounts Inventory API
  slug: open-beds24-inventory-api
- collection_type: open
  name: Beds24 API V2 Accounts Invoices API
  slug: open-beds24-invoices-api
- collection_type: open
  name: Beds24 API V2 Accounts Messages API
  slug: open-beds24-messages-api
- collection_type: open
  name: Beds24 API V2 Accounts Properties API
  slug: open-beds24-properties-api
- collection_type: open
  name: Beds24 API V2
  slug: open-beds24
common:
- group: design
  href: https://artifacts.apis.io/beds24/rules/beds24-rules.yml
  title: ''
  type: Spectral
  url: rules/beds24-rules.yml
- group: design
  href: https://artifacts.apis.io/beds24/json-ld/beds24-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beds24-context.jsonld
- group: design
  href: https://artifacts.apis.io/beds24/vocabulary/beds24-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beds24-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beds24/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beds24/data-model/beds24-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beds24-data-model.yml
- group: design
  href: https://artifacts.apis.io/beds24/errors/beds24-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beds24-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beds24/conformance/beds24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beds24-conformance.yml
- group: other
  href: https://artifacts.apis.io/beds24/overlays/beds24-authentication-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beds24-authentication-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/beds24/llms/beds24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beds24-llms.txt
- group: other
  href: https://artifacts.apis.io/beds24/hosts/beds24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beds24-hosts.yml
- group: build
  href: https://artifacts.apis.io/beds24/integrations/beds24-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/beds24-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beds24/vendors/beds24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beds24-vendors.yml
- group: build
  href: https://artifacts.apis.io/beds24/packages/beds24-packages.yml
  title: ''
  type: SDKs
  url: packages/beds24-packages.yml
- group: build
  href: https://artifacts.apis.io/beds24/packages/beds24-packages.yml
  title: ''
  type: Packages
  url: packages/beds24-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://beds24.com/en/using-beds24/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beds24.com/privacypolicy.html?lang=de
- group: commercial
  title: ''
  type: Pricing
  url: https://beds24.com/en/pricing/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://beds24.com/en/company/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Beds24
- group: company
  title: ''
  type: Website
  url: https://beds24.com
- group: company
  title: ''
  type: Blog
  url: https://beds24.com/en/company/blog
- group: other
  href: https://artifacts.apis.io/beds24/capabilities/beds24-capability-edges.yml
  title: Beds24 Business Capability Map
  type: CapabilityMap
  url: capabilities/beds24-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beds24/agentic-access/beds24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beds24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beds24/security/beds24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beds24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beds24/authentication/beds24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beds24-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://beds24.com
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.beds24.com/index.php/Category:API_V2
- group: commercial
  href: https://artifacts.apis.io/beds24/plans/beds24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beds24-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beds24/rate-limits/beds24-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beds24-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beds24/finops/beds24-finops.yml
  title: ''
  type: FinOps
  url: finops/beds24-finops.yml
created: '2026-07-03'
description: Beds24 provides an all‑in‑one vacation rental management platform that combines a channel manager, property management system (PMS), and online booking engine. It enables property owners and managers to synchronize availability, rates, and reservations across major OTAs such as Booking.com, Airbnb, Expedia, Vrbo, and Google, while also offering a documented REST API (v2 at api.beds24.com/v2, with a legacy JSON/XML v1) for programmatic access to bookings, properties, inventory, calendars, pricing, invoices, channels, and account settings. The API uses expiring access tokens, scoped permissions, optional IP whitelisting, and a credit‑based rate‑limit applied over a rolling five‑minute window, supporting both read and write operations for seamless integration.
finops:
- has_sources: true
  method: generated
  name: Beds24 Finops
  primary_unit: ''
  service_category: Hospitality and Property Management
  slug: beds24-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beds24.png
json_schemas:
- name: Account
  property_count: 5
  slug: beds24-account
- name: AuthenticationDetails
  property_count: 3
  slug: beds24-authentication-details
- name: AvailabilityDay
  property_count: 4
  slug: beds24-availability-day
- name: Booking
  property_count: 19
  slug: beds24-booking
- name: BookingWriteResult
  property_count: 3
  slug: beds24-booking-write-result
- name: BookingWrite
  property_count: 10
  slug: beds24-booking-write
- name: CalendarDay
  property_count: 7
  slug: beds24-calendar-day
- name: CalendarWrite
  property_count: 2
  slug: beds24-calendar-write
- name: Channel
  property_count: 5
  slug: beds24-channel
- name: FixedPrice
  property_count: 9
  slug: beds24-fixed-price
- name: InvoiceItem
  property_count: 8
  slug: beds24-invoice-item
- name: Message
  property_count: 6
  slug: beds24-message
- name: MessageWrite
  property_count: 2
  slug: beds24-message-write
- name: Offer
  property_count: 6
  slug: beds24-offer
- name: Property
  property_count: 8
  slug: beds24-property
- name: Success
  property_count: 4
  slug: beds24-success
- name: Token
  property_count: 2
  slug: beds24-token
- name: TokenSetup
  property_count: 3
  slug: beds24-token-setup
jsonld:
- class_count: 20
  name: Beds24 Context
  property_count: 68
  slug: beds24-context
layout: provider
modified: '2026-10-06'
name: Beds24
nav: Providers
network: true
overview: 'Beds24 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Authentication API, Bookings API, and 5 more. Tagged areas include Vacation Rentals, Hotels, Channel Manager, Property Management System, and Booking Engine.


  The Beds24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beds24''s developer surface includes support, pricing, engineering blog, authentication, documentation, and 25 more developer resources.'
plans:
- name: Beds24 Plans Pricing
  plan_count: 5
  slug: beds24-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: Beds24 Rate Limits
  slug: beds24-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Beds24 API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: beds24-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 44.8
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beds24/beds24-2026-07-25T202622.png
security:
- kind: authentication
  name: Beds24 Authentication
  slug: beds24-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Beds24 Domain Security
  slug: beds24-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: beds24-create-and-retrieve-bookings
  slug: beds24-create-and-retrieve-bookings
  url: https://artifacts.apis.io/beds24/skills/beds24-create-and-retrieve-bookings.md
- name: beds24-invoice-items-sync
  slug: beds24-invoice-items-sync
  url: https://artifacts.apis.io/beds24/skills/beds24-invoice-items-sync.md
- name: beds24-manage-channels
  slug: beds24-manage-channels
  url: https://artifacts.apis.io/beds24/skills/beds24-manage-channels.md
- name: beds24-properties-management
  slug: beds24-properties-management
  url: https://artifacts.apis.io/beds24/skills/beds24-properties-management.md
- name: beds24-update-room-calendar
  slug: beds24-update-room-calendar
  url: https://artifacts.apis.io/beds24/skills/beds24-update-room-calendar.md
slug: beds24
tags:
- Vacation Rentals
- Hotels
- Channel Manager
- Property Management System
- Booking Engine
- Hospitality
- Reservations
website: https://beds24.com
---
