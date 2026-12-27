---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'U-Haul provides do-it-yourself moving and storage services including truck and trailer rentals, self-storage, moving supplies, and U-Box portable storage containers. Partners access dealer management '
  name: U-Haul
  slug: uhaul
- baseURL: https://www.uhaul.com
  baseurl_source: declared
  description: The WssApi API from AMERCO — 12 operation(s) for wssapi.
  name: AMERCO Wss API
  phrasing_intents:
  - id: getV3Test
    intent: Test the API connection
    question: Is there a way to test that my API key works?
  - id: getV3Error
    intent: Test an error response
    question: Can I trigger an error response to test my error handling?
  - id: getV3Locations
    intent: List locations I have access to
    question: Which storage locations can I access?
  - id: getV3LocationByEntity
    intent: Get information about a location
    question: What details are available for a storage location?
  - id: getV3LocationByEntityRentroll
    intent: Get the rent roll for a location
    question: What are the current rents and leases for a location?
  - id: getV3LocationByEntityWaitinglist
    intent: Get the waiting list for a location
    question: Who is on the waiting list for a storage location?
  - id: getV3LocationByEntityReviews
    intent: List reviews for a location
    question: What do customers say about a storage location?
  - id: getV3LocationByEntityImages
    intent: List images for a location
    question: Can I see photos of a storage location?
  phrasing_ops: 13
  slug: amerco-wssapi-api
- baseURL: https://www.uhaul.com
  baseurl_source: declared
  description: The WssApiV4 API from AMERCO — 12 operation(s) for wssapiv4.
  name: AMERCO Wss API V4 API
  phrasing_intents:
  - id: getV4Test
    intent: Test the API connection
    question: Is the API up and responding?
  - id: getV4Error
    intent: Trigger a simulated error
    question: Can I test error handling by simulating an error?
  - id: getV4Locations
    intent: List locations I have access to
    question: Which storage locations can I access?
  - id: getV4LocationByEntity
    intent: Get information about a location
    question: What details are available for a storage location?
  - id: getV4LocationByEntityRentroll
    intent: Get the rent roll for a location
    question: What are the current rents and leases at a location?
  - id: getV4LocationByEntityWaitinglist
    intent: Get the waiting list for a location
    question: Who is waiting for a unit at a location?
  - id: getV4LocationByEntityReviews
    intent: List reviews for a location
    question: What do customers say about a storage location?
  - id: getV4LocationByEntityImages
    intent: List images of a location
    question: Can I see photos of a storage location?
  phrasing_ops: 13
  slug: amerco-wssapiv4-api
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/amerco/rate-limits/amerco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amerco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amerco/finops/amerco-finops.yml
  title: ''
  type: FinOps
  url: finops/amerco-finops.yml
- group: auth
  href: https://artifacts.apis.io/amerco/authentication/amerco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amerco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amerco/security/amerco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amerco-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uhaul.com/Blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.amerco.com/
- group: company
  title: ''
  type: Website
  url: https://www.uhaul.com/
- group: start
  title: ''
  type: Portal
  url: https://www.uhaul.com/Dealer/
- group: docs
  href: https://artifacts.apis.io/amerco/openapi/_original/amerco-webselfstorage-affiliate-api-v4-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/amerco-webselfstorage-affiliate-api-v4-openapi.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.webselfstorage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.webselfstorage.com/
- group: design
  href: https://artifacts.apis.io/amerco/conventions/amerco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amerco-conventions.yml
- group: design
  href: https://artifacts.apis.io/amerco/errors/amerco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amerco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amerco/data-model/amerco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amerco-data-model.yml
- group: other
  href: https://artifacts.apis.io/amerco/overlays/amerco-webselfstorage-affiliate-api-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amerco-webselfstorage-affiliate-api-v4-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amerco/lifecycle/amerco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amerco-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uhaul.com/
- group: design
  href: https://artifacts.apis.io/amerco/conformance/amerco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amerco-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amerco/conformance/amerco-conformance.yml
  title: ''
  type: Compliance
  url: conformance/amerco-conformance.yml
- group: build
  href: https://artifacts.apis.io/amerco/packages/amerco-packages.yml
  title: ''
  type: Packages
  url: packages/amerco-packages.yml
- group: commercial
  href: https://artifacts.apis.io/amerco/plans/amerco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amerco-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amerco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/amerco/llms/amerco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amerco-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.webselfstorage.com/ContactUs
- group: start
  title: ''
  type: SignUp
  url: https://www.webselfstorage.com/SignUp
- group: start
  title: ''
  type: Login
  url: https://www.webselfstorage.com/SignIn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uhaul.com/Legal/TermsOfUse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uhaul.com/Legal/PrivacyPolicy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/u-haul
- group: commercial
  href: https://artifacts.apis.io/amerco/terms/amerco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amerco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amerco/privacy/amerco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amerco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amerco/eligibility/amerco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amerco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amerco/ai-preferences/amerco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amerco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amerco/data-license/amerco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amerco-data-license.yml
created: '2026-03-23'
description: AMERCO, operating as U-Haul Holding Company, is America's largest do-it-yourself moving and storage company. The company provides truck and trailer rentals, self-storage facilities, moving supplies, and portable moving and storage containers through its U-Haul brand. AMERCO operates the Moving Help marketplace connecting consumers to moving service providers, the U-Haul Self-Storage Affiliate Network, and WebSelfStorage management software for independent storage facilities. It also operates AMERITAS Life Insurance and Oxford Life Insurance subsidiaries.
features:
- description: Nationwide network of U-Haul trucks and trailers available through dealer locations with online booking and 24/7 customer support.
  name: Truck and Trailer Rental Network
- description: U-Haul owned and affiliate self-storage facilities with online reservation management and climate-controlled options.
  name: Self-Storage Facilities
- description: Online marketplace connecting consumers to independent moving service providers for loading, unloading, packing, and cleaning services.
  name: Moving Help Marketplace
- description: Partner network for independent self-storage facilities to list inventory and accept reservations through uhaul.com with WebSelfStorage management software.
  name: U-Haul Self-Storage Affiliate Network
- description: Self-storage management application providing reservation management, tenant tracking, payment processing, and reporting for independent storage facilities.
  name: WebSelfStorage Management Software
- description: Portable moving and storage container service with pickup, transport, and delivery options for local and long-distance moves.
  name: U-Box Portable Storage
- description: No-investment dealer program for small businesses to add U-Haul truck and trailer rental to existing product offerings with 21% average commission and weekly direct deposit payments.
  name: Dealer Program
finops:
- has_sources: true
  method: derived
  name: AMERCO Finops
  primary_unit: ''
  service_category: ''
  slug: amerco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amerco.png
integrations:
- description: Platform integration connecting consumers to independent moving service providers nationwide through uhaul.com.
  name: Moving Help Marketplace
- description: AMERCO subsidiary providing life insurance products as part of the broader AMERCO financial services portfolio.
  name: AMERITAS Life Insurance
layout: provider
modified: '2026-09-16'
name: AMERCO
nav: Providers
network: true
overview: 'AMERCO publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Wss API, Wss API V4 API, and 1 more. Tagged areas include Moving, Storage, Truck Rental, Logistics, and Consumer Services.


  The AMERCO catalog on APIs.io includes 1 Spectral governance ruleset.


  AMERCO''s developer surface includes authentication, engineering blog, developer portal, documentation, API reference, support, signup flow, and 27 more developer resources.'
plans:
- name: AMERCO Plans Pricing
  plan_count: 4
  slug: amerco-plans-pricing
press:
- date: ''
  title: U-Haul Parent Company AMERCO Releases Second-Quarter ...
  url: https://www.insideselfstorage.com/suppliers-products/u-haul-parent-company-amerco-releases-second-quarter-financial-results-for-2017-fiscal-year
- date: ''
  title: Sets Date of Name Change to U-Haul Holding Company
  url: https://www.prnewswire.com/news-releases/amerco-announces-transfer-of-listing-of-common-stock-to-the-new-york-stock-exchange-sets-date-of-name-change-to-u-haul-holding-company-301679315.html
- date: ''
  title: Amerco Q1 Revenue Climbed, but Earnings Went Into Reverse ...
  url: https://www.fool.com/investing/2016/08/04/amerco-q1-revenue-climbed-but-earnings-went-into-r.aspx
- date: ''
  title: AMERCO Announces Corporate Name Change, Non ...
  url: https://www.prnewswire.com/news-releases/amerco-announces-corporate-name-change-non-voting-common-stock-dividend-and-other-actions-taken-by-the-boards-independent-special-committee-301657767.html
- date: ''
  title: Amerco Inc. reports earnings for Qtr to Sept 30
  url: https://www.nytimes.com/1994/11/12/business/amerco-inc-reports-earnings-for-qtr-to-sept-30.html
random_paper: 31
rate_limits:
- limit_count: 0
  name: AMERCO Rate Limits
  slug: amerco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: AMERCO API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: amerco-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.41
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 50.0
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 51.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amerco/amerco-2026-06-20T171904.png
security:
- kind: authentication
  name: AMERCO Authentication
  slug: amerco-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AMERCO Domain Security
  slug: amerco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: amerco-facility-inventory-sync
  slug: amerco-facility-inventory-sync
  url: https://artifacts.apis.io/amerco/skills/amerco-facility-inventory-sync.md
- name: amerco-move-in-quote-and-commit
  slug: amerco-move-in-quote-and-commit
  url: https://artifacts.apis.io/amerco/skills/amerco-move-in-quote-and-commit.md
- name: amerco-rent-roll-reporting
  slug: amerco-rent-roll-reporting
  url: https://artifacts.apis.io/amerco/skills/amerco-rent-roll-reporting.md
slug: amerco
tags:
- Moving
- Storage
- Truck Rental
- Logistics
- Consumer Services
- Fortune 1000
- Self Storage
use_cases:
- description: Individuals and families rent trucks and trailers for DIY residential and commercial moves across the U-Haul network.
  name: Local and Long-Distance Moving
- description: Independent storage facility owners manage reservations, payments, and tenant accounts through WebSelfStorage software.
  name: Self-Storage Management
- description: Independent movers offer loading, unloading, and packing services through the Moving Help marketplace on uhaul.com.
  name: Moving Service Provider Marketplace
- description: Small businesses add U-Haul rental services to generate supplemental revenue with zero startup costs and high commissions.
  name: Dealer Business Revenue
website: https://www.amerco.com/
---
