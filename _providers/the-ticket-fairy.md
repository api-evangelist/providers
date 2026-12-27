---
access_model:
  confidence: medium
  label: Public product, undocumented API
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - https://www.ticketfairy.com/event-ticketing/pricing
  - https://www.ticketfairy.com/api/countries/list
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The REST API behind Ticket Fairy''s ticket-buying experience: events, ticket types, time slots, add-ons, promo codes, cart, checkout, payment, orders, issued tickets and face-value resale, plus OAuth t'
  name: The Ticket Fairy REST API
  slug: the-ticket-fairy-rest-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://ticketfairy.com
- group: company
  title: ''
  type: Blog
  url: https://www.ticketfairy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ticketfairy.com/event-ticketing/pricing
- group: start
  title: ''
  type: Login
  url: https://www.ticketfairy.com/login/
- group: start
  title: ''
  type: SignUp
  url: https://manage.ticketfairy.com/welcome
- group: operate
  title: ''
  type: Support
  url: https://www.ticketfairy.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ticketfairy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ticketfairy.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theticketfairy
- group: auth
  href: https://artifacts.apis.io/the-ticket-fairy/security/the-ticket-fairy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-ticket-fairy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-ticket-fairy/llms/the-ticket-fairy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-ticket-fairy-llms.txt
- group: build
  href: https://artifacts.apis.io/the-ticket-fairy/packages/the-ticket-fairy-packages.yml
  title: ''
  type: Packages
  url: packages/the-ticket-fairy-packages.yml
- group: build
  href: https://artifacts.apis.io/the-ticket-fairy/packages/the-ticket-fairy-packages.yml
  title: ''
  type: SDKs
  url: packages/the-ticket-fairy-packages.yml
- group: auth
  href: https://artifacts.apis.io/the-ticket-fairy/authentication/the-ticket-fairy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-ticket-fairy-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/conventions/the-ticket-fairy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-ticket-fairy-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/conventions/the-ticket-fairy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-ticket-fairy-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/errors/the-ticket-fairy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-ticket-fairy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/data-model/the-ticket-fairy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-ticket-fairy-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/components/the-ticket-fairy-components.yml
  title: ''
  type: Components
  url: components/the-ticket-fairy-components.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/conformance/the-ticket-fairy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-ticket-fairy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/the-ticket-fairy/conformance/the-ticket-fairy-conformance.yml
  title: ''
  type: Compliance
  url: conformance/the-ticket-fairy-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/the-ticket-fairy/plans/the-ticket-fairy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-ticket-fairy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-ticket-fairy/rate-limits/the-ticket-fairy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-ticket-fairy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/the-ticket-fairy/lifecycle/the-ticket-fairy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-ticket-fairy-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/the-ticket-fairy/terms/the-ticket-fairy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-ticket-fairy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-ticket-fairy/privacy/the-ticket-fairy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-ticket-fairy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-ticket-fairy/eligibility/the-ticket-fairy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-ticket-fairy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-ticket-fairy/ai-preferences/the-ticket-fairy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-ticket-fairy-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/developer-integration-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/event-marketing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/event-planning-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/event-operations-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/theticketfairy/buyer-ticketing-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ticketfairy.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: The Ticket Fairy is an event ticketing, marketing and operations platform for live events — festivals, club nights, concerts, conferences and tours — operating across the US, UK, Canada, Mexico, the EU, Australia, New Zealand, Singapore, Indonesia and India. Organizers get a ticketing storefront with transparent all-inclusive fees, embedded checkout on their own domain, an event website builder, referral and multi-network ad marketing, door scanning and RFID, face-value anti-scalping resale, payment plans, white-label ticketing, and embedded banking and working capital advanced against ticket sales. It is backed by Y Combinator and 500 Global and reports $300M+ in ticket sales processed. A real REST API exists and parts of it answer anonymously (https://www.ticketfairy.com/api), and the company ships first-party React and React Native checkout SDKs plus a WordPress plugin on npm and GitHub — but as of this pass it publishes no developer portal, no API reference, no machine-readable
  specification and no authentication documentation. It does publish an llms.txt and serves a Markdown twin of every website page.
image: https://www.ticketfairy.com/resources/images/logos/tf_black_long.png
layout: provider
modified: '2026-08-13'
name: The Ticket Fairy
nav: Providers
network: true
overview: 'The Ticket Fairy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Event Management, and Payments.


  The Ticket Fairy''s developer surface includes engineering blog, pricing, signup flow, support, authentication, and 30 more developer resources.'
plans:
- name: The Ticket Fairy Plans Pricing
  plan_count: 0
  slug: the-ticket-fairy-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: The Ticket Fairy Rate Limits
  slug: the-ticket-fairy-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 19.5
      score: 25.4
      weight: 0.15
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 28.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-ticket-fairy/the-ticket-fairy-2026-09-02T163419.png
security:
- kind: authentication
  name: The Ticket Fairy Authentication
  slug: the-ticket-fairy-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Ticket Fairy Domain Security
  slug: the-ticket-fairy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: the-ticket-fairy
tags:
- Company
- Ticketing
- Event
- Event Management
- Payments
- Marketing
- Entertainment
- Checkout
- Festivals
- Live Events
- Embedded Commerce
- Access Control
website: https://ticketfairy.com
---
