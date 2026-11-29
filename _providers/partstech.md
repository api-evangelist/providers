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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: 'A valid JSON Web Token (JWT) is required to access API methods. A JWT access token must be included in the authorization header of each request in the following Bearer schema: ``` Authorization: Beare'
  name: PartsTech Auth API
  slug: partstech-auth-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Easy Registration & Auto-Connect API
  name: PartsTech Auto Connect API
  slug: partstech-auto-connect-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Brands
  name: PartsTech Brands API
  slug: partstech-brands-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Callback
  name: PartsTech Callback Cart API
  slug: partstech-callback-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Custom Cart
  name: PartsTech Custom Cart API
  slug: partstech-custom-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: EX Permissions
  name: PartsTech Ex Permissions API
  slug: partstech-ex-permissions-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Jobs
  name: PartsTech Jobs API
  slug: partstech-jobs-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Local inventory
  name: PartsTech Local Inventory API
  slug: partstech-local-inventory-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Vehicles
  name: PartsTech Mitchell1 API
  slug: partstech-mitchell1-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Labor
  name: PartsTech Mitchell1 Labor API
  slug: partstech-mitchell1-labor-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Fluids
  name: PartsTech Motor Fluids API
  slug: partstech-motor-fluids-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Labor
  name: PartsTech Motor Labor API
  slug: partstech-motor-labor-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Maintenance Schedules
  name: PartsTech Motor Maintenance Schedules API
  slug: partstech-motor-maintenance-schedules-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Specifications
  name: PartsTech Motor Specifications API
  slug: partstech-motor-specifications-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Orders
  name: PartsTech Orders API
  slug: partstech-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Orders methods
  name: PartsTech Partner Orders API
  slug: partstech-partner-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Parts
  name: PartsTech Parts API
  slug: partstech-parts-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Product Characteristics Database
  name: PartsTech Pcdb API
  slug: partstech-pcdb-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Cart with Punchout
  name: PartsTech Punchout Cart API
  slug: partstech-punchout-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Punchout Orders
  name: PartsTech Punchout Orders API
  slug: partstech-punchout-orders-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Quote Methods
  name: PartsTech Punchout Quote API
  slug: partstech-punchout-quote-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Quoting
  name: PartsTech Quoting API
  slug: partstech-quoting-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Search
  name: PartsTech Search API
  slug: partstech-search-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Cart by Session
  name: PartsTech Session Cart API
  slug: partstech-session-cart-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Shop
  name: PartsTech Shop API
  slug: partstech-shop-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Shop methods
  name: PartsTech Shops API
  slug: partstech-shops-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Supplier Preferences
  name: PartsTech Supplier Preferences API
  slug: partstech-supplier-preferences-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Supplier methods
  name: PartsTech Suppliers API
  slug: partstech-suppliers-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Tires
  name: PartsTech Tires API
  slug: partstech-tires-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: User Methods
  name: PartsTech User API
  slug: partstech-user-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Users methods
  name: PartsTech Users API
  slug: partstech-users-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: Vehicle Configuration Database
  name: PartsTech Vcdb API
  slug: partstech-vcdb-api
- baseURL: https://api.partstech.com
  baseurl_source: declared
  description: VIN Methods
  name: PartsTech Vin API
  slug: partstech-vin-api
artifact_total: 45
asyncapis:
- description: ''
  name: Partstech Webhooks
  slug: partstech-webhooks
common:
- group: other
  href: https://artifacts.apis.io/partstech/capabilities/partstech-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/partstech-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/partstech/overlays/partstech-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/partstech-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/partstech/mcp/partstech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/partstech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partstech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://partstech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.partstech.com/openapi.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.partstech.com/openapi.yaml
- group: operate
  title: ''
  type: Support
  url: https://partstech.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://partstech.my.site.com/help/s/
- group: start
  title: ''
  type: GettingStarted
  url: https://partstech.my.site.com/help/s/article/Getting-Started-With-Partstech
- group: company
  title: ''
  type: Blog
  url: https://partstech.com/resource/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/partstech
- group: commercial
  title: ''
  type: Pricing
  url: https://partstech.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.partstech.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.partstech.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partstech.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partstech.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/partstech/plans/partstech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partstech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/partstech/rate-limits/partstech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/partstech-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/partstech/packages/partstech-packages.yml
  title: ''
  type: Packages
  url: packages/partstech-packages.yml
- group: agent
  href: https://artifacts.apis.io/partstech/llms/partstech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partstech-llms.txt
- group: auth
  href: https://artifacts.apis.io/partstech/security/partstech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partstech-domain-security.yml
- group: start
  href: https://artifacts.apis.io/partstech/sandbox/partstech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/partstech-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/partstech/terms/partstech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/partstech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/partstech/privacy/partstech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partstech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/partstech/eligibility/partstech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/partstech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/partstech/ai-preferences/partstech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/partstech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/partstech/data-license/partstech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/partstech-data-license.yml
created: '2026-08-26'
description: PartsTech is a web-based automotive parts and tire procurement platform for repair shops, tire shops and dealers, connecting more than 30,000 shops to 300+ aftermarket parts and tire suppliers across 30,000+ distribution locations through a single search, quote and ordering workflow. Founded by Greg Kirber and Erik St. Pierre and acquired by OEConnection (OEC) in 2025, PartsTech pairs its shop-facing web application with a partner-facing REST API — the PartsTech External API — used by 35+ shop management systems (SMS), point-of-sale and estimating vendors to embed parts search, VIN and license plate decoding, ACES/PCdb/VCdb taxonomy lookups, live wholesale pricing and availability, punchout carts, quoting, tire search, MOTOR and Mitchell 1 labor/maintenance content, order history and local inventory into their own software.
finops:
- has_sources: true
  method: derived
  name: PartsTech Finops
  primary_unit: subscription
  service_category: ''
  slug: partstech-finops
  template: false
image: https://partstech.com/wp-content/uploads/2024/04/partstech-fb-logo.jpg
layout: provider
modified: '2026-08-26'
name: PartsTech
nav: Providers
network: true
overview: 'PartsTech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Auth API, Auto Connect API, Brands API, and 30 more. Tagged areas include Company, Automotive, Auto Parts, Parts Procurement, and Tires.


  The PartsTech catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PartsTech''s developer surface includes documentation, API reference, support, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: PartsTech Plans Pricing
  plan_count: 3
  slug: partstech-plans-pricing
- name: PartsTech Price Estimates
  plan_count: 0
  slug: partstech-price-estimates
random_paper: 12
rate_limits:
- limit_count: 4
  name: PartsTech Rate Limits
  slug: partstech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PartsTech API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: partstech-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 56.5
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 55.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/partstech/partstech-2026-09-02T150917.png
security:
- kind: authentication
  name: PartsTech Authentication
  slug: partstech-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PartsTech Domain Security
  slug: partstech-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: partstech-labor-and-maintenance
  slug: partstech-labor-and-maintenance
- name: partstech-quote-and-order
  slug: partstech-quote-and-order
- name: partstech-tire-quoting
  slug: partstech-tire-quoting
- name: partstech-vehicle-to-parts
  slug: partstech-vehicle-to-parts
slug: partstech
tags:
- Company
- Automotive
- Auto Parts
- Parts Procurement
- Tires
- E-Commerce
- Ordering
- Catalog
- Vehicle Data
- VIN Decoding
- Shop Management
- Punchout
- Marketplace
- Supply Chain
website: https://partstech.com/
---
