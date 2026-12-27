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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Invoiced Agentic Access
  operation_count: 48
  slug: invoiced-agentic-access
  summary_line: 48 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Credit Notes API from Invoiced — 2 operation(s) for credit notes.
  name: Invoiced Credit Notes API
  slug: invoiced-credit-notes-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Customers API from Invoiced — 3 operation(s) for customers.
  name: Invoiced Customers API
  slug: invoiced-customers-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Estimates API from Invoiced — 3 operation(s) for estimates.
  name: Invoiced Estimates API
  slug: invoiced-estimates-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Events API from Invoiced — 2 operation(s) for events.
  name: Invoiced Events API
  slug: invoiced-events-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Invoices API from Invoiced — 5 operation(s) for invoices.
  name: Invoiced Invoices API
  slug: invoiced-invoices-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Items API from Invoiced — 2 operation(s) for items.
  name: Invoiced Items API
  slug: invoiced-items-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Payments API from Invoiced — 2 operation(s) for payments.
  name: Invoiced Payments API
  slug: invoiced-payments-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Plans API from Invoiced — 2 operation(s) for plans.
  name: Invoiced Plans API
  slug: invoiced-plans-api
- baseURL: https://api.invoiced.com
  baseurl_source: declared
  description: The Subscriptions API from Invoiced — 3 operation(s) for subscriptions.
  name: Invoiced Subscriptions API
  slug: invoiced-subscriptions-api
artifact_total: 26
collections:
- collection_type: open
  name: Invoiced Credit Notes API
  slug: open-invoiced-credit-notes-api
- collection_type: open
  name: Invoiced Credit Notes Customers API
  slug: open-invoiced-customers-api
- collection_type: open
  name: Invoiced Credit Notes Estimates API
  slug: open-invoiced-estimates-api
- collection_type: open
  name: Invoiced Credit Notes Events API
  slug: open-invoiced-events-api
- collection_type: open
  name: Invoiced Credit Notes Invoices API
  slug: open-invoiced-invoices-api
- collection_type: open
  name: Invoiced Credit Notes Items API
  slug: open-invoiced-items-api
- collection_type: open
  name: Invoiced Credit Notes Payments API
  slug: open-invoiced-payments-api
- collection_type: open
  name: Invoiced Credit Notes Plans API
  slug: open-invoiced-plans-api
- collection_type: open
  name: Invoiced Credit Notes Subscriptions API
  slug: open-invoiced-subscriptions-api
- collection_type: open
  name: Invoiced API
  slug: open-invoiced
common:
- group: other
  href: https://artifacts.apis.io/invoiced/capabilities/invoiced-capability-edges.yml
  title: Invoiced Business Capability Map
  type: CapabilityMap
  url: capabilities/invoiced-capability-edges.yml
- group: other
  title: Flywire
  type: ParentCompany
  url: https://apis.io/providers/flywire/
- group: agent
  href: https://artifacts.apis.io/invoiced/agentic-access/invoiced-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoiced-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/invoiced/security/invoiced-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoiced-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/invoiced/authentication/invoiced-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoiced-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.invoiced.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Invoiced
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/invoiced
- group: company
  title: ''
  type: Website
  url: https://www.invoiced.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.invoiced.com/api
- group: commercial
  href: https://artifacts.apis.io/invoiced/plans/invoiced-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoiced-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/invoiced/rate-limits/invoiced-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invoiced-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invoiced/finops/invoiced-finops.yml
  title: ''
  type: FinOps
  url: finops/invoiced-finops.yml
created: '2026-06-21'
description: Invoiced is an accounts-receivable and billing automation platform that helps B2B finance teams get paid faster. Its REST API exposes customers, invoices, estimates, credit notes, payments, subscriptions, plans, items, events, and webhooks for automating A/R, payment collection, and subscription billing. Invoiced was acquired by Flywire in 2024.
finops:
- has_sources: true
  method: generated
  name: Invoiced Finops
  primary_unit: ''
  service_category: Financial Operations
  slug: invoiced-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/invoiced.png
layout: provider
modified: '2026-06-21'
name: Invoiced
nav: Providers
network: true
overview: 'Invoiced publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Credit Notes API, Customers API, Estimates API, and 6 more. Tagged areas include Accounts Receivable, Billing, Invoicing, Payments, and Subscription.


  The Invoiced catalog on APIs.io includes 1 Spectral governance ruleset.


  Invoiced''s developer surface includes authentication, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Invoiced Plans Pricing
  plan_count: 2
  slug: invoiced-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Invoiced Rate Limits
  slug: invoiced-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Invoiced API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 1
  slug: invoiced-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoiced/invoiced-2026-07-25T222800.png
security:
- kind: authentication
  name: Invoiced Authentication
  slug: invoiced-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Invoiced Domain Security
  slug: invoiced-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invoiced
tags:
- Accounts Receivable
- Billing
- Invoicing
- Payments
- Subscription
website: https://www.invoiced.com
---
