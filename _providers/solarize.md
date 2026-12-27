---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Solarize meter-to-cash platform — customers, sites, meters, contracts, measurements, readings, invoices, payments, pricing, and outgoing webhooks. JSON over HTTPS, JWT bearer auth, of
  name: Solarize API
  slug: solarize-api
artifact_total: 7
asyncapis:
- description: Outgoing webhooks deliver entity lifecycle and bill-run events to an external endpoint configured in the Solarize app (Settings > Notifications), where the endpoint URL, optional headers, and triggeri
  name: Solarize Outgoing Webhooks
  slug: solarize-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/solarize/plans/solarize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solarize-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solarize.de/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.solarize.de/en/solution
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.solarize.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.solarize.energy/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.solarize.energy/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.solarize.energy/customer-onboarding
- group: operate
  title: ''
  type: Support
  url: https://www.solarize.de/en/contact?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://www.solarize.de/blog?hsLang=en
- group: start
  title: ''
  type: Login
  url: https://app.solarize.energy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solarize.de/en/solution
- group: operate
  title: ''
  type: StatusPage
  url: https://solarize.statuspage.io
- group: auth
  href: https://artifacts.apis.io/solarize/authentication/solarize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solarize-authentication.yml
- group: design
  href: https://artifacts.apis.io/solarize/conventions/solarize-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solarize-conventions.yml
- group: operate
  href: https://artifacts.apis.io/solarize/rate-limits/solarize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solarize-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/solarize/lifecycle/solarize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solarize-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solarize/lifecycle/solarize-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/solarize-lifecycle.yml
- group: docs
  href: https://artifacts.apis.io/solarize/asyncapi/solarize-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/solarize-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/solarize/asyncapi/solarize-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/solarize-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/solarize/data-model/solarize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solarize-data-model.yml
- group: agent
  href: https://artifacts.apis.io/solarize/mcp/solarize-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/solarize-mcp.yml
- group: design
  href: https://artifacts.apis.io/solarize/conformance/solarize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solarize-conformance.yml
- group: auth
  href: https://artifacts.apis.io/solarize/security/solarize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solarize-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/solarize/llms/solarize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solarize-llms.txt
created: '2026-07-17'
description: Solarize is a German energy software company offering a meter-to-cash billing platform as a software-as-a-service for utilities, municipal utilities (Stadtwerke), and energy providers. The platform converts metering data into a revenue stream through automated billing and invoicing, metering data management, monitoring and reporting, and flexible electricity-product configuration. Solarize exposes a REST API at api.solarize.energy covering customers, sites, meters, contracts, measurements, readings, invoices, payments, pricing, and outgoing webhooks, enabling open-architecture integration with ERP, CRM, and metering-operator systems.
finops:
- has_sources: true
  method: derived
  name: Solarize Finops
  primary_unit: ''
  service_category: ''
  slug: solarize-finops
  template: true
image: https://api-docs.solarize.energy/_next/static/media/solarize-api-docs.b9d189f5.png
layout: provider
modified: '2026-10-06'
name: Solarize
nav: Providers
network: true
overview: 'Solarize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Billing, Metering, and Utilities.


  The Solarize catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Solarize''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 17 more developer resources.'
plans:
- name: Solarize Plans Pricing
  plan_count: 0
  slug: solarize-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Solarize Rate Limits
  slug: solarize-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.2
      score: 11.4
      weight: 0.15
    base: 38.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 38.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solarize/solarize-2026-09-02T160114.png
security:
- kind: authentication
  name: Solarize Authentication
  slug: solarize-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Solarize Domain Security
  slug: solarize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solarize
tags:
- Company
- Energy
- Billing
- Metering
- Utilities
- Meter-to-Cash
- Software-as-a-Service
website: https://www.solarize.de/en/solution
---
