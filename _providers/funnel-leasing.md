---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Single-customer integration API for the Funnel leasing platform — create prospects in the CRM, schedule property tours/appointments, and process lease applications. Resources include Appointments, Com
  name: Funnel Customer API
  slug: funnel-customer-api
- description: Reusable, multi-customer integration API for partners and platform providers (not tied to a single customer account). Areas include Appointment Booking, Community Details, Prospects & Leads, Communica
  name: Funnel Partner API
  slug: funnel-partner-api
artifact_total: 5
asyncapis:
- description: ''
  name: Funnel Leasing Webhooks
  slug: funnel-leasing-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://funnelleasing.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.funnelleasing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.funnelleasing.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.funnelleasing.com/apis/customer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.funnelleasing.com/apis/customer-api/authentication
- group: auth
  href: https://artifacts.apis.io/funnel-leasing/authentication/funnel-leasing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funnel-leasing-authentication.yml
- group: design
  href: https://artifacts.apis.io/funnel-leasing/asyncapi/funnel-leasing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/funnel-leasing-webhooks.yml
- group: design
  href: https://artifacts.apis.io/funnel-leasing/errors/funnel-leasing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/funnel-leasing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/funnel-leasing/conventions/funnel-leasing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/funnel-leasing-conventions.yml
- group: design
  href: https://artifacts.apis.io/funnel-leasing/lifecycle/funnel-leasing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/funnel-leasing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/funnel-leasing/conformance/funnel-leasing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funnel-leasing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/funnel-leasing/security/funnel-leasing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funnel-leasing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/funnel-leasing/llms/funnel-leasing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funnel-leasing-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://funnelleasing.com/products/packages/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://funnelleasing.com/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://funnelleasing.com/contact/
- group: start
  title: ''
  type: Login
  url: https://nestiolistings.com/login/
- group: other
  href: https://artifacts.apis.io/funnel-leasing/privacy/funnel-leasing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/funnel-leasing-privacy-policy.yml
created: '2026-07-17'
description: Funnel Leasing provides AI-infused CRM and property management software for multifamily (apartment) operators. The platform centralizes the leasing lifecycle from prospect to resident with a next-generation CRM, an AI Virtual Leasing Agent, voice AI insights, marketing automation, and a resident portal (Nestio ResApp), and integrates with property management systems including Yardi, RentManager, and Entrata. Funnel exposes a Customer API for single-account integrations (creating prospects, scheduling tours, and processing lease applications) and a Partner API for reusable, multi-customer integrations, plus an outbound webhooks surface. Formerly known as Nestio.
image: https://static.funnelleasing.com/archer/dist/assets/img/funnel-logos/favicon.png
layout: provider
modified: '2026-07-19'
name: Funnel Leasing
nav: Providers
network: true
overview: 'Funnel Leasing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Property Management, and Multifamily.


  The Funnel Leasing catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Funnel Leasing''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, support, and 12 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.8
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funnel-leasing/funnel-leasing-2026-07-25T215321.png
security:
- kind: authentication
  name: Funnel Leasing Authentication
  slug: funnel-leasing-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Funnel Leasing Domain Security
  slug: funnel-leasing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: funnel-leasing
tags:
- Company
- Real Estate
- PropTech
- Property Management
- Multifamily
- Leasing
- CRM
- Webhook
website: https://funnelleasing.com/
---
