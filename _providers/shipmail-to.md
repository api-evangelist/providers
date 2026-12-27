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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 146
  human_in_the_loop: 6
  name: Shipmail Agentic Access
  operation_count: 241
  slug: shipmail-to-agentic-access
  summary_line: 241 operations · 146 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Newsletter audiences and their subscribers.
  name: Shipmail Audiences API
  slug: shipmail-to-audiences-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: The Automations API from Shipmail — 4 operation(s) for automations.
  name: Shipmail Automations API
  slug: shipmail-to-automations-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: One-off booking links that stop after a number of bookings.
  name: Shipmail Booking Links API
  slug: shipmail-to-booking-links-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Booking pages for scheduling meetings.
  name: Shipmail Booking Pages API
  slug: shipmail-to-booking-pages-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Calendar events and single-mailbox availability.
  name: Shipmail Calendar API
  slug: shipmail-to-calendar-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: The Capabilities API from Shipmail — 1 operation(s) for capabilities.
  name: Shipmail Capabilities API
  slug: shipmail-to-capabilities-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Customers, their reply times, notes and fields.
  name: Shipmail Customers API
  slug: shipmail-to-customers-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Manage custom email domains.
  name: Shipmail Domains API
  slug: shipmail-to-domains-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Fetch webhook events with your API key when you cannot receive a webhook.
  name: Shipmail Event Queues API
  slug: shipmail-to-event-queues-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Create and manage mailboxes on your domains.
  name: Shipmail Mailboxes API
  slug: shipmail-to-mailboxes-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Organization members.
  name: Shipmail Members API
  slug: shipmail-to-members-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Send email and retrieve messages.
  name: Shipmail Messages API
  slug: shipmail-to-messages-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Create, test, and schedule newsletter campaigns.
  name: Shipmail Newsletters API
  slug: shipmail-to-newsletters-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: 'Organization settings: the default time zone and AI switches.'
  name: Shipmail Organization API
  slug: shipmail-to-organization-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: SMTP sign-ins that send as one transactional sender.
  name: Shipmail SMTP Credentials API
  slug: shipmail-to-smtp-credentials-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: API health and public documentation search.
  name: Shipmail Status API
  slug: shipmail-to-status-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: The Suppressions API from Shipmail — 4 operation(s) for suppressions.
  name: Shipmail Suppressions API
  slug: shipmail-to-suppressions-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Stored transactional email templates with versions.
  name: Shipmail Templates API
  slug: shipmail-to-templates-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: View and reply to email threads.
  name: Shipmail Threads API
  slug: shipmail-to-threads-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Sending subdomains and sender addresses for your app's transactional email.
  name: Shipmail Transactional Email API
  slug: shipmail-to-transactional-email-api
- baseURL: https://shipmail.to/api/v1
  baseurl_source: declared
  description: Subscribe to real-time event notifications.
  name: Shipmail Webhooks API
  slug: shipmail-to-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Shipmail To Webhooks
  slug: shipmail-to-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shipmail-to/agentic-access/shipmail-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipmail-to-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shipmail-to/rate-limits/shipmail-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipmail-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipmail-to/plans/shipmail-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipmail-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/rules/shipmail-to-rules.yml
  title: ''
  type: Spectral
  url: rules/shipmail-to-rules.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/json-ld/shipmail-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipmail-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipmail-to/vocabulary/shipmail-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipmail-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/asyncapi/shipmail-to-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipmail-to-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/data-model/shipmail-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipmail-to-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shipmail-to/changelog/shipmail-to-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipmail-to-changelog.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/conventions/shipmail-to-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shipmail-to-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/conventions/shipmail-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipmail-to-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shipmail-to/authentication/shipmail-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipmail-to-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/errors/shipmail-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipmail-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipmail-to/conformance/shipmail-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipmail-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipmail-to/llms/shipmail-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipmail-to-llms.txt
- group: auth
  href: https://artifacts.apis.io/shipmail-to/well-known/shipmail-to-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipmail-to-security.txt
- group: agent
  href: https://artifacts.apis.io/shipmail-to/well-known/shipmail-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipmail-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipmail-to/hosts/shipmail-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipmail-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipmail-to/vendors/shipmail-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipmail-to-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipmail.to/terms
- group: operate
  title: ''
  type: Support
  url: https://shipmail.to/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipmail.to/
- group: auth
  title: ''
  type: Security
  url: https://shipmail.to/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipmail.to/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://shipmail.to/pricing
- group: start
  title: ''
  type: Login
  url: https://shipmail.to/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shipmail.to/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://shipmail.to/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://shipmail.to/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://shipmail.to/docs/guides/email-for-ai-agents
- group: docs
  title: ''
  type: APIReference
  url: https://shipmail.to/docs
- group: auth
  href: https://artifacts.apis.io/shipmail-to/scopes/shipmail-to-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shipmail-to-scopes.yml
- group: auth
  href: https://artifacts.apis.io/shipmail-to/security/shipmail-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shipmail-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipmail-to/security/shipmail-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipmail-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipmail.to/
created: '2026-11-24'
description: Shipmail provides modern business email hosting with shared inboxes, calendars, newsletters, AI‑assistant, and a programmable API. Teams can manage mailboxes, custom domains, and automate workflows via the API, while data stays encrypted in transit and at rest. Pricing starts at $4 per month per mailbox, with scalable plans for growing organizations.
image: https://shipmail.to/opengraph-image
json_schemas:
- name: BookingPage
  property_count: 31
  slug: shipmail-to-booking-page
- name: CreateBookingPageRequest
  property_count: 26
  slug: shipmail-to-create-booking-page-request
- name: CreateNewsletterRequest
  property_count: 20
  slug: shipmail-to-create-newsletter-request
- name: Newsletter
  property_count: 55
  slug: shipmail-to-newsletter
- name: UpdateBookingPageRequest
  property_count: 26
  slug: shipmail-to-update-booking-page-request
- name: UpdateNewsletterRequest
  property_count: 20
  slug: shipmail-to-update-newsletter-request
jsonld:
- class_count: 120
  name: Shipmail To Context
  property_count: 308
  slug: shipmail-to-context
layout: provider
modified: '2026-11-24'
name: Shipmail
nav: Providers
network: true
overview: 'Shipmail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Audiences API, Automations API, Booking Links API, and 18 more. Tagged areas include Email, Business, Artificial Intelligence, and Collaboration.


  The Shipmail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shipmail''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 28 more developer resources.'
plans:
- name: Shipmail Plans Pricing
  plan_count: 4
  slug: shipmail-to-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 7
  name: Shipmail Rate Limits
  slug: shipmail-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Shipmail API Rules
  rule_count: 72
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 15
  slug: shipmail-to-rules
scopes:
- name: Shipmail Scopes
  scope_count: 45
  slug: shipmail-to-scopes
  summary_line: 45 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 61.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 9.5
      total: 21
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Shipmail Authentication
  slug: shipmail-to-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Shipmail Domain Security
  slug: shipmail-to-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shipmail Vulnerability Disclosure
  slug: shipmail-to-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shipmail-to
tags:
- Email
- Business
- Artificial Intelligence
- Collaboration
website: https://shipmail.to/
---
