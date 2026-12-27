---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 1
apis:
- description: REST API for the Zenoti beauty/wellness/fitness platform covering centers, appointments, guests, invoices and payments, memberships, packages, gift cards, classes, opportunities, employees, and webhoo
  name: Zenoti API
  slug: zenoti-api
artifact_total: 8
asyncapis:
- description: ''
  name: Zenoti Webhooks
  slug: zenoti-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/zenoti/plans/zenoti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenoti-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: http://www.zenoti.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zenoti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenoti.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenoti.com/reference/generate-an-access-token
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenoti.com/docs/create-the-backend-app-and-generate-a-new-api-key.md
- group: operate
  title: ''
  type: Support
  url: https://help.zenoti.com
- group: company
  title: ''
  type: Blog
  url: https://www.zenoti.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zenoti.com/pricing-zenoti
- group: start
  title: ''
  type: SignUp
  url: https://www.zenoti.com/book-a-demo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zenoti.com/
- group: design
  href: https://artifacts.apis.io/zenoti/lifecycle/zenoti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenoti-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/authentication/zenoti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenoti-authentication.yml
- group: design
  href: https://artifacts.apis.io/zenoti/conventions/zenoti-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenoti-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenoti/errors/zenoti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenoti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenoti/asyncapi/zenoti-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenoti-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zenoti/conformance/zenoti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenoti-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/security/zenoti-trust-center.yml
  title: ''
  type: Compliance
  url: security/zenoti-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/zenoti/mcp/zenoti-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zenoti-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zenoti/llms/zenoti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenoti-llms.txt
- group: agent
  href: https://artifacts.apis.io/zenoti/well-known/zenoti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenoti-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/well-known/zenoti-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenoti-security.txt
- group: auth
  href: https://artifacts.apis.io/zenoti/security/zenoti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenoti-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/security/zenoti-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zenoti-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/security/zenoti-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zenoti-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zenoti/security/zenoti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zenoti-trust-center.yml
created: '2026-07-17'
description: Zenoti is an AI-powered, all-in-one cloud management platform for the beauty, wellness, and fitness industries, serving 30,000+ salons, spas, medspas, barbershops, and fitness centers across 50+ countries. It covers online booking, point of sale and payments, memberships, packages, gift cards, loyalty, marketing, staff scheduling, and business intelligence. Zenoti exposes a large REST API (~283 documented operations) with API-key and bearer-token authentication, signed webhooks, page-number pagination, and per-organization rate limiting, letting partners build custom booking, membership-sale, product-sale, gift-card, and CRM/opportunity workflows on top of the platform.
finops:
- has_sources: true
  method: derived
  name: Zenoti Finops
  primary_unit: ''
  service_category: ''
  slug: zenoti-finops
  template: true
image: https://www.zenoti.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Zenoti
nav: Providers
network: true
overview: 'Zenoti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Beauty, Wellness, and Spa.


  The Zenoti catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Zenoti''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Zenoti Plans Pricing
  plan_count: 2
  slug: zenoti-plans-pricing
random_paper: 25
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 42.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.67
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 43.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenoti/zenoti-2026-08-17T083047.png
security:
- kind: authentication
  name: Zenoti Authentication
  slug: zenoti-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zenoti Domain Security
  slug: zenoti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zenoti Vulnerability Disclosure
  slug: zenoti-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zenoti Trust Center
  slug: zenoti-trust-center
  summary_line: SOC 1, SOC 2, PCI DSS (Level 1), ISO/IEC 27001:2022, HIPAA, CCPA, GDPR, HDS, JAWDA Data Certification, NF525, PHIPA, PIPEDA, Quebec Law 25, DPDPA, VPAT
slug: zenoti
tags:
- Company
- Services
- Beauty
- Wellness
- Spa
- Salon
- Fitness
- Booking
- Payments
- Software-as-a-Service
website: http://www.zenoti.com
---
