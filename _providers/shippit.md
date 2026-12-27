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
    error_semantics: verified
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
    pagination_ratio: na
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Shippit Agentic Access
  operation_count: 10
  slug: shippit-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Initiate carrier bookings for orders.
  name: Shippit Book API
  slug: shippit-book-api
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Retrieve shipping labels and documents for an order.
  name: Shippit Label API
  slug: shippit-label-api
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Merchant account settings, operating hours, and webhooks.
  name: Shippit Merchant API
  slug: shippit-merchant-api
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Create, retrieve, update, and cancel shipping orders.
  name: Shippit Orders API
  slug: shippit-orders-api
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Live multi-carrier shipping quotes.
  name: Shippit Quote API
  slug: shippit-quote-api
- baseURL: https://app.shippit.com/api/3
  baseurl_source: declared
  description: Pull-based order tracking.
  name: Shippit Tracking API
  slug: shippit-tracking-api
artifact_total: 21
collections:
- collection_type: open
  name: Shippit Book API
  slug: open-shippit-book-api
- collection_type: open
  name: Shippit Book Label API
  slug: open-shippit-label-api
- collection_type: open
  name: Shippit Book Merchant API
  slug: open-shippit-merchant-api
- collection_type: open
  name: Shippit Book Orders API
  slug: open-shippit-orders-api
- collection_type: open
  name: Shippit Book Quote API
  slug: open-shippit-quote-api
- collection_type: open
  name: Shippit Book Tracking API
  slug: open-shippit-tracking-api
- collection_type: open
  name: Shippit API
  slug: open-shippit
common:
- group: auth
  href: https://artifacts.apis.io/shippit/security/shippit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shippit-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shippit.com/resources/blog
- group: other
  href: https://artifacts.apis.io/shippit/capabilities/shippit-capability-edges.yml
  title: Shippit Business Capability Map
  type: CapabilityMap
  url: capabilities/shippit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shippit/agentic-access/shippit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shippit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shippit/security/shippit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shippit/authentication/shippit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shippit
- group: company
  title: ''
  type: Website
  url: https://www.shippit.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shippit.com/
- group: commercial
  href: https://artifacts.apis.io/shippit/plans/shippit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shippit/rate-limits/shippit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shippit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shippit/finops/shippit-finops.yml
  title: ''
  type: FinOps
  url: finops/shippit-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shippit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.shippit.com/api_guide/intro.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.shippit.com/en-US/shippit/article/3Yl9qnmY-get-started-with-shippit-apis
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.shippit.com/changelog/introduction.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shippit.com/
- group: operate
  title: ''
  type: Support
  url: https://support.shippit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shippit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.shippit.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.shippit.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shippit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shippit.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/shippit/terms/shippit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shippit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shippit/privacy/shippit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shippit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shippit/eligibility/shippit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shippit-eligibility.yml
created: '2026-07-12'
description: Shippit is an Australian multi-carrier shipping and fulfillment platform for retailers and e-commerce merchants across Australia, New Zealand, and Southeast Asia. Its REST API (v3) lets merchants request live carrier quotes, create and cancel orders, book consignments with carriers, retrieve A6 shipping labels and pick slips, and track parcels via pull requests or push webhooks. Authentication is a per-merchant API key passed as an HTTP Bearer token, with a staging sandbox and a production environment.
finops:
- has_sources: true
  method: generated
  name: Shippit Finops
  primary_unit: ''
  service_category: Shipping and Logistics
  slug: shippit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippit.png
layout: provider
modified: '2026-10-21'
name: Shippit
nav: Providers
network: true
overview: 'Shippit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Book API, Label API, Merchant API, and 3 more. Tagged areas include Shipping, Logistics, Fulfillment, Australia, and Asia Pacific.


  The Shippit catalog on APIs.io includes 1 Spectral governance ruleset.


  Shippit''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, changelog, support, and 19 more developer resources.'
plans:
- name: Shippit Plans Pricing
  plan_count: 3
  slug: shippit-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Shippit Rate Limits
  slug: shippit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Shippit API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: shippit-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.43
  coverage:
    artifact_dirs: 22
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shippit/shippit-2026-09-02T155233.png
security:
- kind: authentication
  name: Shippit Authentication
  slug: shippit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shippit Domain Security
  slug: shippit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shippit Vulnerability Disclosure
  slug: shippit-vulnerability-disclosure
  summary_line: no policy recorded
slug: shippit
tags:
- Shipping
- Logistics
- Fulfillment
- Australia
- Asia Pacific
- Multi-Carrier
- Labels
- Tracking
- Parcel
- E-commerce Logistics
- Software-as-a-Service
website: https://www.shippit.com
---
