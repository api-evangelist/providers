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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: TicketSpice Agentic Access
  operation_count: 32
  slug: ticketspice-agentic-access
  summary_line: 32 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Coupons API from TicketSpice — 4 operation(s) for coupons.
  name: TicketSpice Coupons API
  slug: ticketspice-coupons-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Customers API from TicketSpice — 2 operation(s) for customers.
  name: TicketSpice Customers API
  slug: ticketspice-customers-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Forms API from TicketSpice — 3 operation(s) for forms.
  name: TicketSpice Forms API
  slug: ticketspice-forms-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from TicketSpice — 1 operation(s) for health.
  name: TicketSpice Health API
  slug: ticketspice-health-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Orders API from TicketSpice — 2 operation(s) for orders.
  name: TicketSpice Orders API
  slug: ticketspice-orders-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Registrants API from TicketSpice — 4 operation(s) for registrants.
  name: TicketSpice Registrants API
  slug: ticketspice-registrants-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Subscriptions API from TicketSpice — 2 operation(s) for subscriptions.
  name: TicketSpice Subscriptions API
  slug: ticketspice-subscriptions-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Tickets API from TicketSpice — 2 operation(s) for tickets.
  name: TicketSpice Tickets API
  slug: ticketspice-tickets-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Transactions API from TicketSpice — 2 operation(s) for transactions.
  name: TicketSpice Transactions API
  slug: ticketspice-transactions-api
- baseURL: https://api.webconnex.com/v2/public
  baseurl_source: declared
  description: The Webhooks API from TicketSpice — 5 operation(s) for webhooks.
  name: TicketSpice Webhooks API
  slug: ticketspice-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons API
  slug: open-ticketspice-coupons-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Customers API
  slug: open-ticketspice-customers-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Forms API
  slug: open-ticketspice-forms-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Health API
  slug: open-ticketspice-health-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Orders API
  slug: open-ticketspice-orders-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Registrants API
  slug: open-ticketspice-registrants-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Subscriptions API
  slug: open-ticketspice-subscriptions-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Tickets API
  slug: open-ticketspice-tickets-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Transactions API
  slug: open-ticketspice-transactions-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public) Coupons Webhooks API
  slug: open-ticketspice-webhooks-api
- collection_type: open
  name: TicketSpice API (Webconnex v2 Public)
  slug: open-ticketspice
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ticketspice.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ticketspice.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/ticketspice/capabilities/ticketspice-capability-edges.yml
  title: TicketSpice Business Capability Map
  type: CapabilityMap
  url: capabilities/ticketspice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ticketspice/agentic-access/ticketspice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ticketspice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ticketspice/security/ticketspice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketspice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ticketspice/authentication/ticketspice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ticketspice-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webconnex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webconnex
- group: company
  title: ''
  type: Website
  url: https://www.ticketspice.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webconnex.io/api/v2/
- group: commercial
  href: https://artifacts.apis.io/ticketspice/plans/ticketspice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ticketspice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ticketspice/rate-limits/ticketspice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ticketspice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ticketspice/finops/ticketspice-finops.yml
  title: ''
  type: FinOps
  url: finops/ticketspice-finops.yml
created: '2026-07-05'
description: TicketSpice is an online event ticketing platform built by Webconnex that lets organizers design fully customizable ticketing pages and sell tickets for events, festivals, tours, and immersive experiences at a flat 99-cent per-ticket fee. TicketSpice is powered by the shared Webconnex REST API (base https://api.webconnex.com/v2/public), the same read-and-manage API surface behind Webconnex products RegFox, RedPodium, and GivingFuel. Callers pass a product parameter of ticketspice and authenticate with an apiKey header to search and view orders, registrants, tickets, transactions, customers, forms, and inventory, manage coupons and webhooks, and check registrants in and out. API access is provisioned per account with an API key and is gated to higher-tier plans.
finops:
- has_sources: true
  method: generated
  name: TicketSpice Finops
  primary_unit: ''
  service_category: Event Ticketing and Registration
  slug: ticketspice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ticketspice.png
layout: provider
modified: '2026-10-06'
name: TicketSpice
nav: Providers
network: true
overview: 'TicketSpice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Coupons API, Customers API, Forms API, and 7 more. Tagged areas include Event Ticketing, Ticketing, Event, Registration, and Payments.


  The TicketSpice catalog on APIs.io includes 1 Spectral governance ruleset.


  TicketSpice''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: TicketSpice Plans Pricing
  plan_count: 3
  slug: ticketspice-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: TicketSpice Rate Limits
  slug: ticketspice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: TicketSpice API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: ticketspice-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ticketspice/ticketspice-2026-09-02T163714.png
security:
- kind: authentication
  name: TicketSpice Authentication
  slug: ticketspice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TicketSpice Domain Security
  slug: ticketspice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ticketspice
tags:
- Event Ticketing
- Ticketing
- Event
- Registration
- Payments
- Webconnex
website: https://www.ticketspice.com
---
