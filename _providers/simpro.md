---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Simpro Agentic Access
  operation_count: 52
  slug: simpro-agentic-access
  summary_line: 52 operations · 27 acting
api_count: 1
apis:
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Company information on the build (multi-company aware).
  name: Simpro Companies API
  slug: simpro-companies-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Accounting cost center setup.
  name: Simpro Cost Centers API
  slug: simpro-cost-centers-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Company and individual customers that receive invoices.
  name: Simpro Customers API
  slug: simpro-customers-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Customer invoicing.
  name: Simpro Invoices API
  slug: simpro-invoices-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Job lifecycle - scheduling, stock, assets, forms, and billing.
  name: Simpro Jobs API
  slug: simpro-jobs-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Quote creation and management.
  name: Simpro Quotes API
  slug: simpro-quotes-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Resource and staff scheduling records.
  name: Simpro Schedules API
  slug: simpro-schedules-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Customer sites and service locations.
  name: Simpro Sites API
  slug: simpro-sites-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Inventory held on storage devices.
  name: Simpro Stock API
  slug: simpro-stock-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Purchase orders raised to vendors/suppliers.
  name: Simpro Vendor Orders API
  slug: simpro-vendor-orders-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Webhook subscriptions for build event notifications.
  name: Simpro Webhooks API
  slug: simpro-webhooks-api
artifact_total: 30
collections:
- collection_type: open
  name: Simpro REST Companies API
  slug: open-simpro-companies-api
- collection_type: open
  name: Simpro REST Companies Cost Centers API
  slug: open-simpro-cost-centers-api
- collection_type: open
  name: Simpro REST Companies Customers API
  slug: open-simpro-customers-api
- collection_type: open
  name: Simpro REST Companies Invoices API
  slug: open-simpro-invoices-api
- collection_type: open
  name: Simpro REST Companies Jobs API
  slug: open-simpro-jobs-api
- collection_type: open
  name: Simpro REST Companies Quotes API
  slug: open-simpro-quotes-api
- collection_type: open
  name: Simpro REST Companies Schedules API
  slug: open-simpro-schedules-api
- collection_type: open
  name: Simpro REST Companies Sites API
  slug: open-simpro-sites-api
- collection_type: open
  name: Simpro REST Companies Stock API
  slug: open-simpro-stock-api
- collection_type: open
  name: Simpro REST Companies Vendor Orders API
  slug: open-simpro-vendor-orders-api
- collection_type: open
  name: Simpro REST Companies Webhooks API
  slug: open-simpro-webhooks-api
- collection_type: open
  name: Simpro REST API
  slug: open-simpro
common:
- group: company
  title: ''
  type: Blog
  url: https://www.simprogroup.com/blog
- group: other
  href: https://artifacts.apis.io/simpro/capabilities/simpro-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/simpro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simpro/agentic-access/simpro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simpro/security/simpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simpro/authentication/simpro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpro-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simpro-software
- group: company
  title: ''
  type: Website
  url: https://www.simprogroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.simprogroup.com/
- group: commercial
  href: https://artifacts.apis.io/simpro/plans/simpro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simpro/rate-limits/simpro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simpro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simpro/finops/simpro-finops.yml
  title: ''
  type: FinOps
  url: finops/simpro-finops.yml
created: '2026-07-12'
description: Simpro (simPRO) is field service management and project/business management software for the trades - electrical, plumbing, HVAC, security, fire, and other contractors. It covers the full workflow of estimating, quoting, job management, scheduling and dispatch, asset maintenance, inventory and catalog, purchasing, timesheets, and invoicing. The Simpro REST API v1.0 exposes these resources over HTTPS, but it is not a shared public API - each API runs on the customer's own Simpro Premium build (host https://your-build.simprosuite.com) and is authenticated with OAuth2 credentials provisioned by that build's administrator. Resources are nested under a company at /api/v1.0/companies/{companyID}/... where companyID is 0 on single-company builds.
finops:
- has_sources: true
  method: generated
  name: Simpro Finops
  primary_unit: ''
  service_category: Field Service Management Software
  slug: simpro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simpro.png
layout: provider
modified: '2026-10-06'
name: Simpro
nav: Providers
network: true
overview: 'Simpro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Companies API, Cost Centers API, Customers API, and 8 more. Tagged areas include Field Service Management, Trade, Job Management, Project Management, and Scheduling.


  The Simpro catalog on APIs.io includes 1 Spectral governance ruleset.


  Simpro''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Simpro Plans Pricing
  plan_count: 3
  slug: simpro-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Simpro Rate Limits
  slug: simpro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Simpro API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: simpro-rules
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 13.2
    developer_ergonomics: 21.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simpro/simpro-2026-09-02T155602.png
security:
- kind: authentication
  name: Simpro Authentication
  slug: simpro-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Simpro Domain Security
  slug: simpro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simpro
tags:
- Field Service Management
- Trade
- Job Management
- Project Management
- Scheduling
- Inventory
- Estimating
- Workforce
- Software-as-a-Service
- Contractors
website: https://www.simprogroup.com/
---
