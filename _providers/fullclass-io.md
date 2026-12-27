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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 67.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: FullClass Agentic Access
  operation_count: 63
  slug: fullclass-io-agentic-access
  summary_line: 63 operations · 32 acting
api_count: 2
apis:
- description: 'A read-only remote Model Context Protocol endpoint for studio reporting: schedule, single-event status, fill rates, events that need promoting, bookings, revenue and attendance. MCP clients connect wi'
  name: FullClass MCP Server
  slug: fullclass-mcp
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Create and manage bookings for events.
  name: FullClass Bookings API
  slug: fullclass-io-bookings-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Public tenant configuration used by browser widgets and SDK integrations.
  name: FullClass Configuration API
  slug: fullclass-io-configuration-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Multi-session courses booked as a single purchase that fans out across all sessions.
  name: FullClass Courses API
  slug: fullclass-io-courses-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Customer account registration, and reading customers back. The read endpoints need a secret key.
  name: FullClass Customers API
  slug: fullclass-io-customers-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Error reporting from the embedded booking widget. Unauthenticated.
  name: FullClass Diagnostics API
  slug: fullclass-io-diagnostics-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Scheduled class sessions, plus the checkout seat holds taken against them.
  name: FullClass Events API
  slug: fullclass-io-events-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: 'Issue and look up gift cards. There is no endpoint that spends one: a card is redeemed inside `POST /bookings` (`gift_card_codes`), or by staff with **Apply gift card** on the booking page. `POST /gif'
  name: FullClass Gift Cards API
  slug: fullclass-io-gift-cards-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Auto-renewing memberships. List the plans on sale and buy one; the card is saved and charged each period.
  name: FullClass Memberships API
  slug: fullclass-io-memberships-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Validate promo codes before applying them to a booking.
  name: FullClass Promo Codes API
  slug: fullclass-io-promo-codes-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: The Referrals API from FullClass, for referrals.
  name: FullClass Referrals API
  slug: fullclass-io-referrals-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: Reading the seats currently offered to people waiting on a sold-out event. Secret key only.
  name: FullClass Waitlists API
  slug: fullclass-io-waitlists-api
- baseURL: https://app.fullclass.io/v1
  baseurl_source: declared
  description: REST-hook subscriptions — how an integration registers its own callback URL instead of a studio typing one into Settings. Secret key only.
  name: FullClass Webhooks API
  slug: fullclass-io-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Fullclass Io Webhooks
  slug: fullclass-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/fullclass-io/asyncapi/fullclass-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fullclass-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fullclass-io/mcp/fullclass-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fullclass-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fullclass-io/agentic-access/fullclass-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fullclass-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fullclass-io/rate-limits/fullclass-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fullclass-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fullclass-io/plans/fullclass-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fullclass-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/rules/fullclass-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fullclass-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/json-ld/fullclass-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fullclass-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fullclass-io/vocabulary/fullclass-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fullclass-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fullclass-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/data-model/fullclass-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fullclass-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/components/fullclass-io-components.yml
  title: ''
  type: Components
  url: components/fullclass-io-components.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/conventions/fullclass-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fullclass-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/conventions/fullclass-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fullclass-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fullclass.io/security
- group: auth
  title: ''
  type: Security
  url: https://fullclass.io/security.html
- group: auth
  href: https://artifacts.apis.io/fullclass-io/scopes/fullclass-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fullclass-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fullclass-io/lifecycle/fullclass-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fullclass-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/NHO08OZvEO
- group: design
  href: https://artifacts.apis.io/fullclass-io/lifecycle/fullclass-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fullclass-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/errors/fullclass-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fullclass-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fullclass-io/conformance/fullclass-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fullclass-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fullclass-io/llms/fullclass-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fullclass-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fullclass-io/mcp/fullclass-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fullclass-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/fullclass-io/well-known/fullclass-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fullclass-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fullclass-io/well-known/fullclass-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fullclass-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fullclass-io/hosts/fullclass-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fullclass-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fullclass-io/integrations/fullclass-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fullclass-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fullclass-io/vendors/fullclass-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fullclass-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fullclass-io/packages/fullclass-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fullclass-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fullclass-io/packages/fullclass-io-packages.yml
  title: ''
  type: Packages
  url: packages/fullclass-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fullclass-io/authentication/fullclass-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fullclass-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fullclass.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.fullclass.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.fullclass.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fullclass.io/features/developer-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://app.fullclass.io/help/start-here.html
- group: operate
  title: ''
  type: Support
  url: https://app.fullclass.io/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://fullclass.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.fullclass.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.fullclass.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.fullclass.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.fullclass.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://app.fullclass.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.fullclass.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://app.fullclass.io/privacy
- group: auth
  href: https://artifacts.apis.io/fullclass-io/security/fullclass-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fullclass-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fullclass-io/security/fullclass-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fullclass-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fullclass-io/security/fullclass-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullclass-io-domain-security.yml
- group: other
  title: ''
  type: DataResidency
  url: https://fullclass.io/security.html
- group: other
  title: ''
  type: ExitAssistance
  url: https://fullclass.io/security.html
created: '2026-12-25'
description: FullClass is class booking software for studios, instructors and workshops that run classes, appointments and multi-session courses, with hosted booking pages, an embeddable booking widget, payments through Stripe or Square, gift cards, class passes, memberships, waivers, promo codes and referrals. Developers integrate through the FullClass booking REST API (tenant pk_/sk_ API keys with scopes), outbound signed webhooks, a WordPress plugin, and a read-only remote MCP endpoint that lets AI assistants such as Claude and ChatGPT answer reporting questions about a studio. FullClass is operated by DevShop Software Inc.
image: https://fullclass.io/og-image.png
json_schemas:
- name: AppointmentClass
  property_count: 25
  slug: fullclass-io-appointment-class
- name: BookingListItem
  property_count: 31
  slug: fullclass-io-booking-list-item
- name: Course
  property_count: 39
  slug: fullclass-io-course
- name: Event
  property_count: 50
  slug: fullclass-io-event
- name: GiftCardPurchaseRequest
  property_count: 30
  slug: fullclass-io-gift-card-purchase-request
- name: TenantConfig
  property_count: 63
  slug: fullclass-io-tenant-config
jsonld:
- class_count: 63
  name: Fullclass Io Context
  property_count: 357
  slug: fullclass-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.fullclass.io requiring OAuth.
  name: FullClass MCP Server
  slug: fullclass-mcp-server
modified: '2026-12-25'
name: FullClass
nav: Providers
network: true
overview: 'FullClass publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bookings API, Configuration API, Courses API, and 10 more. Tagged areas include Company, Booking, Scheduling, Classes, and Studio.


  The FullClass catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FullClass'' developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 43 more developer resources.'
plans:
- name: FullClass Plans Pricing
  plan_count: 5
  slug: fullclass-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 11
  name: FullClass Rate Limits
  slug: fullclass-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: FullClass API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: fullclass-io-rules
scopes:
- name: FullClass Scopes
  scope_count: 11
  slug: fullclass-io-scopes
  summary_line: 11 scopes
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.08
      facet: regulatory
      mean: 19.5
      score: 60.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 60.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FullClass Authentication
  slug: fullclass-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FullClass Domain Security
  slug: fullclass-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FullClass Vulnerability Disclosure
  slug: fullclass-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FullClass Trust Center
  slug: fullclass-io-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: fullclass-io-book-a-class
  slug: fullclass-io-book-a-class
  url: https://artifacts.apis.io/fullclass-io/skills/fullclass-io-book-a-class.md
- name: fullclass-io-cancel-a-booking
  slug: fullclass-io-cancel-a-booking
  url: https://artifacts.apis.io/fullclass-io/skills/fullclass-io-cancel-a-booking.md
- name: fullclass-io-manage-webhooks
  slug: fullclass-io-manage-webhooks
  url: https://artifacts.apis.io/fullclass-io/skills/fullclass-io-manage-webhooks.md
- name: fullclass-io-sell-a-gift-card
  slug: fullclass-io-sell-a-gift-card
  url: https://artifacts.apis.io/fullclass-io/skills/fullclass-io-sell-a-gift-card.md
slug: fullclass-io
tags:
- Company
- Booking
- Scheduling
- Classes
- Studio
- Event
- Payments
- Gift Cards
- Membership
- MCP
- Webhook
website: https://fullclass.io/
---
