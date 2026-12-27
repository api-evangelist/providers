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
  - sandbox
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: BookingMachine Agentic Access
  operation_count: 31
  slug: bookingmachine-io-agentic-access
  summary_line: 31 operations · 14 acting
api_count: 1
apis:
- description: 'A remote Model Context Protocol server (Streamable HTTP) that offers the Agent API''s operations as tools for an AI app: business profile, services, requirements, quote, availability, hold, release, bo'
  name: BookingMachine MCP Server
  slug: bookingmachine-mcp-server
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: The business’s own records, for its own software. An API key is required.
  name: BookingMachine Account API
  slug: bookingmachine-io-account-api
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: Holding a time and booking it.
  name: BookingMachine Booking API
  slug: bookingmachine-io-booking-api
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: Who a business is, what it sells and what it needs to know.
  name: BookingMachine Businesses API
  slug: bookingmachine-io-businesses-api
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: For organizations that set businesses up for other people. A partner’s API key is required.
  name: BookingMachine Partner API
  slug: bookingmachine-io-partner-api
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: A real price and real free times.
  name: BookingMachine Prices and times API
  slug: bookingmachine-io-prices-and-times-api
- baseURL: https://api.bookingmachine.io/v1
  baseurl_source: declared
  description: The Reviews API from BookingMachine, for reviews.
  name: BookingMachine Reviews API
  slug: bookingmachine-io-reviews-api
artifact_total: 25
asyncapis:
- description: ''
  name: Bookingmachine Io Webhooks
  slug: bookingmachine-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/asyncapi/bookingmachine-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bookingmachine-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bookingmachine-io/agentic-access/bookingmachine-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bookingmachine-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bookingmachine-io/rate-limits/bookingmachine-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bookingmachine-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bookingmachine-io/plans/bookingmachine-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookingmachine-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/rules/bookingmachine-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bookingmachine-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/json-ld/bookingmachine-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bookingmachine-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/vocabulary/bookingmachine-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bookingmachine-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bookingmachine-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/data-model/bookingmachine-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bookingmachine-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/components/bookingmachine-io-components.yml
  title: ''
  type: Components
  url: components/bookingmachine-io-components.yml
- group: operate
  href: https://artifacts.apis.io/bookingmachine-io/changelog/bookingmachine-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bookingmachine-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/conventions/bookingmachine-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bookingmachine-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/conventions/bookingmachine-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bookingmachine-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/bookingmachine-io/sandbox/bookingmachine-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bookingmachine-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/lifecycle/bookingmachine-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bookingmachine-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/errors/bookingmachine-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bookingmachine-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/errors/bookingmachine-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bookingmachine-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bookingmachine-io/conformance/bookingmachine-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bookingmachine-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bookingmachine-io/llms/bookingmachine-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bookingmachine-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bookingmachine-io/mcp/bookingmachine-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bookingmachine-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/bookingmachine-io/hosts/bookingmachine-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bookingmachine-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bookingmachine-io/integrations/bookingmachine-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bookingmachine-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bookingmachine-io/vendors/bookingmachine-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bookingmachine-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bookingmachine.io/status
- group: auth
  href: https://artifacts.apis.io/bookingmachine-io/authentication/bookingmachine-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bookingmachine-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bookingmachine-io/security/bookingmachine-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookingmachine-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bookingmachine.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bookingmachine.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://bookingmachine.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://bookingmachine.io/developers/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://bookingmachine.io/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://bookingmachine.io/help
- group: company
  title: ''
  type: Blog
  url: https://bookingmachine.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://bookingmachine.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dcblack87
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dcblack87/BookingMachine
- group: commercial
  title: ''
  type: Pricing
  url: https://bookingmachine.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bookingmachine.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://bookingmachine.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bookingmachine.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bookingmachine.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://bookingmachine.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bookingmachine.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://bookingmachine.io/privacy
created: '2026-12-24'
description: 'BookingMachine is an embeddable, quote-first booking engine for local service businesses such as cleaners, groomers, detailers, photographers, trainers and tradespeople: instant quotes from the business''s own pricing rules, online scheduling, deposits and payments through Stripe, quotes and invoices, a CRM, reviews and a free bookable website. Its Agent API and a remote MCP server let software and AI apps read a business, get its real price, find free times, hold a slot and ask for a booking, while API keys and partner keys act for a business''s own bookings, customers, quotes and webhooks.'
image: https://bookingmachine.io/brand/paper/icon-512.png
json_schemas:
- name: AccountBookingList
  property_count: 4
  slug: bookingmachine-io-account-booking-list
- name: AccountQuoteList
  property_count: 4
  slug: bookingmachine-io-account-quote-list
- name: AccountQuote
  property_count: 22
  slug: bookingmachine-io-account-quote
- name: BookingRequest
  property_count: 10
  slug: bookingmachine-io-booking-request
- name: Business
  property_count: 17
  slug: bookingmachine-io-business
- name: Requirements
  property_count: 15
  slug: bookingmachine-io-requirements
jsonld:
- class_count: 35
  name: Bookingmachine Io Context
  property_count: 110
  slug: bookingmachine-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bookingmachine.io over streamable HTTP; 12 tools listed.
  name: BookingMachine MCP server
  slug: bookingmachine
modified: '2026-12-24'
name: BookingMachine
nav: Providers
network: true
overview: 'BookingMachine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Booking API, Businesses API, and 4 more. Tagged areas include Company, Booking, Scheduling, Appointments, and Local Services.


  The BookingMachine catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BookingMachine''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: BookingMachine Plans Pricing
  plan_count: 6
  slug: bookingmachine-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: BookingMachine Rate Limits
  slug: bookingmachine-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: BookingMachine API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: bookingmachine-io-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: BookingMachine Authentication
  slug: bookingmachine-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BookingMachine Domain Security
  slug: bookingmachine-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: book-a-local-service
  slug: bookingmachine-io-book-a-local-service
  url: https://artifacts.apis.io/bookingmachine-io/skills/bookingmachine-io-book-a-local-service.md
- name: manage-business-bookings
  slug: bookingmachine-io-manage-business-bookings
  url: https://artifacts.apis.io/bookingmachine-io/skills/bookingmachine-io-manage-business-bookings.md
- name: provision-a-business-as-partner
  slug: bookingmachine-io-provision-a-business-as-partner
  url: https://artifacts.apis.io/bookingmachine-io/skills/bookingmachine-io-provision-a-business-as-partner.md
slug: bookingmachine-io
tags:
- Company
- Booking
- Scheduling
- Appointments
- Local Services
- Quotes
- Payments
- MCP
- AI Agents
website: https://bookingmachine.io/
---
