---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 192
  human_in_the_loop: 1
  name: meetergo Agentic Access
  operation_count: 340
  slug: meetergo-com-agentic-access
  summary_line: 340 operations · 192 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API for Meetergo platform offering scheduling, CRM, video meetings, digital signatures and invoicing.
  name: Meetergo Platform API
  slug: meetergo-platform-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The appointment API from meetergo — 4 operation(s) for appointment.
  name: meetergo Appointment API
  slug: meetergo-com-appointment-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage existing appointments
  name: meetergo Appointment V4 API
  slug: meetergo-com-appointment-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage pending attendee approvals (Beta)
  name: meetergo Attendee Pending V4 API
  slug: meetergo-com-attendee-pending-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage attendee details and notes
  name: meetergo Attendee V4 API
  slug: meetergo-com-attendee-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage weekly schedules and availability settings
  name: meetergo Availability API
  slug: meetergo-com-availability-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Override availability for specific dates
  name: meetergo Availability Exception API
  slug: meetergo-com-availability-exception-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Query available time slots for booking
  name: meetergo Booking Availability V4 API
  slug: meetergo-com-booking-availability-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Configure various booking page types
  name: meetergo Booking Link V4 API
  slug: meetergo-com-booking-link-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Create new bookings
  name: meetergo Booking V4 API
  slug: meetergo-com-booking-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: OAuth callbacks for calendar providers
  name: meetergo Calendar Auth V4 API
  slug: meetergo-com-calendar-auth-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Connect and sync external calendars
  name: meetergo Calendar Connections V4 API
  slug: meetergo-com-calendar-connections-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Files attached to contacts, deals and companies
  name: meetergo CRM Attachments API
  slug: meetergo-com-crm-attachments-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Logged calls, messages and meetings on contacts, deals and companies
  name: meetergo CRM Communications API
  slug: meetergo-com-crm-communications-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The CRM Companies API from meetergo — 7 operation(s) for crm companies.
  name: meetergo CRM Companies API
  slug: meetergo-com-crm-companies-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Create, find, and update the people in your CRM, including their custom data fields
  name: meetergo CRM Contacts API
  slug: meetergo-com-crm-contacts-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Create, update, and track deals through pipeline stages (incl. per-deal activity history)
  name: meetergo CRM Deals API
  slug: meetergo-com-crm-deals-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Read the email history synced from connected mailboxes (read-only)
  name: meetergo CRM Email Sync API
  slug: meetergo-com-crm-email-sync-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Notes on contacts, deals and companies
  name: meetergo CRM Notes API
  slug: meetergo-com-crm-notes-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage pipelines and their stages
  name: meetergo CRM Pipelines API
  slug: meetergo-com-crm-pipelines-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The CRM Settings API from meetergo — 2 operation(s) for crm settings.
  name: meetergo CRM Settings API
  slug: meetergo-com-crm-settings-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Tasks on contacts, deals and companies
  name: meetergo CRM Tasks API
  slug: meetergo-com-crm-tasks-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Define the custom fields a contact can carry; their `name` is the key used in a contact's additionalData
  name: meetergo Data Fields API
  slug: meetergo-com-data-fields-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Read, create and update Docs pages and spreadsheets
  name: meetergo Documents API
  slug: meetergo-com-documents-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Reassign meetings to other hosts
  name: meetergo Handoff V4 API
  slug: meetergo-com-handoff-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The Invoicing Branches API from meetergo — 4 operation(s) for invoicing branches.
  name: meetergo Invoicing Branches API
  slug: meetergo-com-invoicing-branches-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: 'Offers and invoices: create a draft, finalize it into a numbered e-invoice, send it, record payments, and run Mahnwesen'
  name: meetergo Invoicing Documents API
  slug: meetergo-com-invoicing-documents-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Reusable products for invoice line items
  name: meetergo Invoicing Products API
  slug: meetergo-com-invoicing-products-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Recurring schedules, billing runs over completed meetings, buyer prefill, and DATEV export
  name: meetergo Invoicing Recurring API
  slug: meetergo-com-invoicing-recurring-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The Invoicing Sellers API from meetergo — 4 operation(s) for invoicing sellers.
  name: meetergo Invoicing Sellers API
  slug: meetergo-com-invoicing-sellers-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Seller details, tax treatment, bank accounts, and number ranges
  name: meetergo Invoicing Settings API
  slug: meetergo-com-invoicing-settings-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Reusable meeting type configurations (Beta)
  name: meetergo Meeting Type Template V4 API
  slug: meetergo-com-meeting-type-template-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Configure meeting templates with durations, buffers, and conferencing
  name: meetergo Meeting Type V4 API
  slug: meetergo-com-meeting-type-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Create single-use booking links
  name: meetergo One Time Booking Link V4 API
  slug: meetergo-com-one-time-booking-link-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: 'For meetergo Partners: create and manage customer workspaces, get workspace tokens, users, billing and commissions'
  name: meetergo Partner API
  slug: meetergo-com-partner-api-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage user profile pages
  name: meetergo Personal Page V4 API
  slug: meetergo-com-personal-page-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage provisional/unconfirmed bookings (Beta)
  name: meetergo Provisional Booking V4 API
  slug: meetergo-com-provisional-booking-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Manage queue user groups (Beta)
  name: meetergo Queue User Group V4 API
  slug: meetergo-com-queue-user-group-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Round-robin and queue-based routing (Beta)
  name: meetergo Queue V4 API
  slug: meetergo-com-queue-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Send PDFs for e-signature and download the signed, eIDAS-grade document (DocuSeal-compatible)
  name: meetergo Signatures V4 API
  slug: meetergo-com-signatures-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: The space API from meetergo — 22 operation(s) for space.
  name: meetergo Space API
  slug: meetergo-com-space-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Create and manage users in your workspace
  name: meetergo User V4 API
  slug: meetergo-com-user-v4-api
- baseURL: https://api.meetergo.com
  baseurl_source: declared
  description: Send and receive WhatsApp messages by phone number and read conversation history
  name: meetergo WhatsApp V4 API
  slug: meetergo-com-whatsapp-v4-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/meetergo-com/capabilities/meetergo-com-capability-edges.yml
  title: meetergo Business Capability Map
  type: CapabilityMap
  url: capabilities/meetergo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meetergo-com/agentic-access/meetergo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meetergo-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/meetergo-com/rate-limits/meetergo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meetergo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meetergo-com/plans/meetergo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetergo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meetergo-com/rules/meetergo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/meetergo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/meetergo-com/json-ld/meetergo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meetergo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/meetergo-com/vocabulary/meetergo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meetergo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meetergo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meetergo-com/data-model/meetergo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meetergo-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://meetergo.com/en/security
- group: auth
  href: https://artifacts.apis.io/meetergo-com/authentication/meetergo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meetergo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/meetergo-com/errors/meetergo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meetergo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meetergo-com/conformance/meetergo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meetergo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meetergo-com/llms/meetergo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetergo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/meetergo-com/a2a/meetergo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meetergo-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/meetergo-com/well-known/meetergo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meetergo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/meetergo-com/well-known/meetergo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetergo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetergo-com/hosts/meetergo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meetergo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetergo-com/vendors/meetergo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meetergo-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://meetergo.com/pl/integracje/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetergo.com/es/aviso-legal
- group: operate
  title: ''
  type: Support
  url: https://help.meetergo.com/
- group: auth
  title: ''
  type: Security
  url: https://meetergo.com/en/security
- group: operate
  title: ''
  type: Roadmap
  url: https://meetergo.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetergo.com/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://meetergo.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://meetergo.com/en/press
- group: other
  title: ''
  type: Leadership
  url: https://cal.meetergo.com/team/sales/democall
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.meetergo.com/developer-docs/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://meetergo.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://meetergo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.meetergo.com/developer-docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.meetergo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.meetergo.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/meetergo-com/security/meetergo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meetergo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meetergo-com/security/meetergo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meetergo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meetergo-com/security/meetergo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetergo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetergo.com/
created: '2026-11-18'
description: Meetergo provides an all‑in‑one business platform offering appointment booking, video meetings, CRM, digital signatures, invoicing and more. The SaaS solution is GDPR‑compliant, hosted on EU servers, and integrates 18 business apps to help companies manage scheduling, customer relations and payments from a single interface.
image: https://meetergo.com/api/og/main?lang=de
jsonld:
- class_count: 120
  name: Meetergo Com Context
  property_count: 778
  slug: meetergo-com-context
layout: provider
modified: '2026-11-18'
name: meetergo
nav: Providers
network: true
overview: 'meetergo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Appointment API, Appointment V4 API, Attendee Pending V4 API, and 40 more. Tagged areas include Software-as-a-Service, Scheduling, CRM, Video Meetings, and Invoicing.


  The meetergo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  meetergo''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 31 more developer resources.'
plans:
- name: meetergo Plans Pricing
  plan_count: 6
  slug: meetergo-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: meetergo Rate Limits
  slug: meetergo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: meetergo API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 11
  slug: meetergo-com-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 62.1
    discoverability: 87.5
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/meetergo-com/meetergo-com-2026-12-08T230629.png
security:
- kind: authentication
  name: meetergo Authentication
  slug: meetergo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: meetergo Domain Security
  slug: meetergo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: meetergo Vulnerability Disclosure
  slug: meetergo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: meetergo Trust Center
  slug: meetergo-com-trust-center
  summary_line: ISO 27001, GDPR
slug: meetergo-com
tags:
- Software-as-a-Service
- Scheduling
- CRM
- Video Meetings
- Invoicing
website: https://meetergo.com/
---
