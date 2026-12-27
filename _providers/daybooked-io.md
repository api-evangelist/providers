---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 10
  name: daybooked Agentic Access
  operation_count: 93
  slug: daybooked-io-agentic-access
  summary_line: 93 operations · 57 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP where every daybooked API operation is a tool named like the operation with an underscore (bookings_create). Claude Code and Cursor connect with an API key in th
  name: daybooked MCP Server
  slug: daybooked-mcp-server
- description: 'OCTO (Open Connectivity for Tours, Activities and Attractions) endpoint for resellers, OTAs and hubs: OCTO Core plus the octo/pricing and octo/content capabilities. Suppliers, products, availability a'
  name: daybooked OCTO API
  slug: daybooked-octo-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The automations API from daybooked, for automations.
  name: daybooked Automations API
  slug: daybooked-io-automations-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The availability API from daybooked, for availability.
  name: daybooked Availability API
  slug: daybooked-io-availability-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The billing API from daybooked, for billing.
  name: daybooked Billing API
  slug: daybooked-io-billing-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The bookings API from daybooked, for bookings.
  name: daybooked Bookings API
  slug: daybooked-io-bookings-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The closed_days API from daybooked, for closed_days.
  name: daybooked Closed Days API
  slug: daybooked-io-closed-days-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The conversations API from daybooked, for conversations.
  name: daybooked Conversations API
  slug: daybooked-io-conversations-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The customers API from daybooked, for customers.
  name: daybooked Customers API
  slug: daybooked-io-customers-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The events API from daybooked, for events.
  name: daybooked Events API
  slug: daybooked-io-events-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The gift_cards API from daybooked, for gift_cards.
  name: daybooked Gift Cards API
  slug: daybooked-io-gift-cards-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The look API from daybooked, for look.
  name: daybooked Look API
  slug: daybooked-io-look-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The membership_plans API from daybooked, for membership_plans.
  name: daybooked Membership Plans API
  slug: daybooked-io-membership-plans-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The memberships API from daybooked, for memberships.
  name: daybooked Memberships API
  slug: daybooked-io-memberships-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The messages API from daybooked, for messages.
  name: daybooked Messages API
  slug: daybooked-io-messages-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The offerings API from daybooked, for offerings.
  name: daybooked Offerings API
  slug: daybooked-io-offerings-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The org API from daybooked, for org.
  name: daybooked Org API
  slug: daybooked-io-org-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The pack_types API from daybooked, for pack_types.
  name: daybooked Pack Types API
  slug: daybooked-io-pack-types-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The promo_codes API from daybooked, for promo_codes.
  name: daybooked Promo Codes API
  slug: daybooked-io-promo-codes-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The proposals API from daybooked, for proposals.
  name: daybooked Proposals API
  slug: daybooked-io-proposals-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The reports API from daybooked, for reports.
  name: daybooked Reports API
  slug: daybooked-io-reports-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The saved_replies API from daybooked, for saved_replies.
  name: daybooked Saved Replies API
  slug: daybooked-io-saved-replies-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The series API from daybooked, for series.
  name: daybooked Series API
  slug: daybooked-io-series-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The sessions API from daybooked, for sessions.
  name: daybooked Sessions API
  slug: daybooked-io-sessions-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The sms_sender API from daybooked, for sms_sender.
  name: daybooked Sms Sender API
  slug: daybooked-io-sms-sender-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The sms_texts API from daybooked, for sms_texts.
  name: daybooked Sms Texts API
  slug: daybooked-io-sms-texts-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The waitlist API from daybooked, for waitlist.
  name: daybooked Waitlist API
  slug: daybooked-io-waitlist-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The waiver API from daybooked, for waiver.
  name: daybooked Waiver API
  slug: daybooked-io-waiver-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The waiver_signatures API from daybooked, for waiver_signatures.
  name: daybooked Waiver Signatures API
  slug: daybooked-io-waiver-signatures-api
- baseURL: https://daybooked.io/api/v1
  baseurl_source: declared
  description: The webhooks API from daybooked, for webhooks.
  name: daybooked Webhooks API
  slug: daybooked-io-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Daybooked Io Webhooks Catalog
  slug: daybooked-io-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/daybooked-io/agentic-access/daybooked-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daybooked-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/daybooked-io/rate-limits/daybooked-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daybooked-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daybooked-io/plans/daybooked-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daybooked-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/rules/daybooked-io-rules.yml
  title: ''
  type: Spectral
  url: rules/daybooked-io-rules.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/vocabulary/daybooked-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daybooked-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daybooked-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/asyncapi/daybooked-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/daybooked-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/components/daybooked-io-components.yml
  title: ''
  type: Components
  url: components/daybooked-io-components.yml
- group: operate
  href: https://artifacts.apis.io/daybooked-io/changelog/daybooked-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daybooked-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/conventions/daybooked-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/daybooked-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/conventions/daybooked-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daybooked-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/security/daybooked-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/daybooked-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/scopes/daybooked-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daybooked-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/lifecycle/daybooked-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daybooked-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/errors/daybooked-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/daybooked-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/errors/daybooked-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daybooked-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daybooked-io/conformance/daybooked-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daybooked-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daybooked-io/llms/daybooked-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daybooked-io-llms.txt
- group: build
  href: https://artifacts.apis.io/daybooked-io/mcp/daybooked-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/daybooked-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/daybooked-io/mcp/daybooked-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daybooked-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/well-known/daybooked-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/daybooked-io-security.txt
- group: agent
  href: https://artifacts.apis.io/daybooked-io/well-known/daybooked-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daybooked-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/daybooked-io/hosts/daybooked-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/daybooked-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/daybooked-io/integrations/daybooked-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/daybooked-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daybooked-io/vendors/daybooked-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/daybooked-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/authentication/daybooked-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daybooked-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/security/daybooked-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/daybooked-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/daybooked-io/security/daybooked-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daybooked-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daybooked.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://daybooked.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://daybooked.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://daybooked.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://daybooked.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://daybooked.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://daybooked.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://daybooked.io/login?new=1
- group: start
  title: ''
  type: Login
  url: https://daybooked.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daybooked.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daybooked.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://daybooked.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://daybooked.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://daybooked.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://daybooked.io/legal
created: '2026-12-24'
description: daybooked (daybooked.io, operated by Wise Mountain) is booking software for classes, private lessons and appointments, and equipment rentals. Businesses take bookings on their own website with a one-tag widget or a hosted booking page, and run offerings, availability, holds, bookings, customers, waivers, waitlists, guest messaging, gift cards, packs and memberships over a REST API described by a public OpenAPI 3.1 document, signed webhooks, an event feed, a remote MCP server where every API operation is a tool, and an OCTO endpoint for resellers and OTAs.
image: https://daybooked.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at daybooked.io over streamable HTTP requiring an API key; 93 tools listed.
  name: daybooked MCP Server
  slug: daybooked-mcp-server
modified: '2026-12-24'
name: daybooked
nav: Providers
network: true
overview: 'daybooked publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Automations API, Availability API, Billing API, and 27 more. Tagged areas include Company, Booking, Scheduling, Appointments, and Classes.


  The daybooked catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  daybooked''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 36 more developer resources.'
plans:
- name: daybooked Plans Pricing
  plan_count: 5
  slug: daybooked-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: daybooked Rate Limits
  slug: daybooked-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: daybooked API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: daybooked-io-rules
scopes:
- name: daybooked Scopes
  scope_count: 1
  slug: daybooked-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: daybooked Authentication
  slug: daybooked-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: daybooked Domain Security
  slug: daybooked-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: daybooked Vulnerability Disclosure
  slug: daybooked-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: book-a-slot
  slug: daybooked-io-book-a-slot
  url: https://artifacts.apis.io/daybooked-io/skills/daybooked-io-book-a-slot.md
- name: follow-booking-events
  slug: daybooked-io-follow-booking-events
  url: https://artifacts.apis.io/daybooked-io/skills/daybooked-io-follow-booking-events.md
- name: hold-and-confirm
  slug: daybooked-io-hold-and-confirm
  url: https://artifacts.apis.io/daybooked-io/skills/daybooked-io-hold-and-confirm.md
slug: daybooked-io
tags:
- Company
- Booking
- Scheduling
- Appointments
- Classes
- Rentals
- Reservations
- MCP
- Webhook
- OCTO
- Tours and Activities
website: https://daybooked.io/
---
