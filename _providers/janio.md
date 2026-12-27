---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Janio''s production REST API for cross-border logistics: order creation and batch order management, unified multi-carrier tracking, rate and transit-time quotes, shipping label and customs document gen'
  name: Janio Logistics API
  slug: janio-logistics-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/janio/security/janio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.janio.asia/
- group: agent
  href: https://artifacts.apis.io/janio/llms/janio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/janio-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.janio.asia/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.janio.asia/resources/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.janio.asia/pricing
- group: start
  title: ''
  type: Login
  url: https://app.janio.asia/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.janio.asia/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.janio.asia/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.janio.asia/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.janio.asia/faq
- group: company
  title: ''
  type: About
  url: https://www.janio.asia/about
- group: other
  title: ''
  type: CaseStudies
  url: https://www.janio.asia/case-studies
- group: company
  title: ''
  type: Careers
  url: https://www.janio.asia/careers
- group: commercial
  href: https://artifacts.apis.io/janio/plans/janio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/janio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/janio/rate-limits/janio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/janio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/janio/conformance/janio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/janio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/janio/conformance/janio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/janio-conformance.yml
- group: design
  href: https://artifacts.apis.io/janio/lifecycle/janio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/janio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/janio/conventions/janio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/janio-conventions.yml
- group: build
  href: https://artifacts.apis.io/janio/packages/janio-packages.yml
  title: ''
  type: Packages
  url: packages/janio-packages.yml
- group: commercial
  href: https://artifacts.apis.io/janio/terms/janio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/janio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/janio/privacy/janio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/janio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/janio/eligibility/janio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/janio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/janio/data-license/janio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/janio-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Janio runs a live production REST API — https://api.janio.asia/api/order/orders/ answers 403 {"detail":"Permission denied."} — but ships no machine-readable contract at any probed location, and the Integrations page's only route to the reference is a "Request API Documentation" button that leads to the /contact sales form, above Janio's own line "API documentation is available upon request".
  evidence:
  - status: 403
    url: https://api.janio.asia/api/order/orders/
  - status: 404
    url: https://api.janio.asia/openapi.json
  - status: 200
    url: https://www.janio.asia/integrations
  - status: 200
    url: https://www.janio.asia/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-23'
description: Janio is a Singapore-headquartered fourth-party logistics (4PL) provider serving Southeast Asia and Greater China. Rather than owning trucks or warehouses, Janio orchestrates a network of 500+ vetted carriers and 3PLs on a customer's behalf under one contract, one invoice and one SLA, across land, air and ocean freight plus warehousing. Its platform covers multi-carrier allocation, logistics-as-a-service, strategic procurement, a supply-chain control tower and automated freight invoice audit. Janio publishes a production REST API at api.janio.asia for order creation, tracking, rating, label generation, inventory sync and webhook events, together with pre-built Shopify, WooCommerce and Magento connectors — but the API reference itself is released only on request through the sales contact form, so no machine-readable contract is publicly available.
image: https://www.janio.asia/brand/janio-icon.png
layout: provider
modified: '2026-08-23'
name: Janio
nav: Providers
network: true
overview: 'Janio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, Shipping, Fourth-Party Logistics, and Cross-border eCommerce.


  Janio''s developer surface includes support, engineering blog, pricing, FAQ, and 21 more developer resources.'
plans:
- name: Janio Plans Pricing
  plan_count: 4
  slug: janio-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Janio Rate Limits
  slug: janio-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 27.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 27.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: SG
      standard: pdpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/janio/janio-2026-09-02T150157.png
security:
- kind: domain-security
  name: Janio Domain Security
  slug: janio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: janio
tags:
- Logistics
- Supply Chain
- Shipping
- Fourth-Party Logistics
- Cross-border eCommerce
- Freight
- Tracking
- Southeast Asia
- Singapore
- Company
website: https://www.janio.asia/
---
