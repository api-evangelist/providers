---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: RESTful API providing access to Kelley Blue Book vehicle data, values, and content. Endpoints cover vehicle information, new and used pricing, expert and consumer ratings and reviews, cost-of-ownershi
  name: InfoDriver Web Service (IDWS) 4.0
  slug: idws
- description: High-volume vehicle identification number processing service for enriching large vehicle inventories with KBB data and valuations. Suited for lenders, fleet operators, and auction platforms.
  name: Batch VIN Service
  slug: batch-vin
- description: Vehicle info, pricing, configuration, plus much more
  name: Kelley Blue Book
  slug: kelley-blue-book
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/kbb/llms/kbb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kbb-llms.txt
- group: auth
  href: https://artifacts.apis.io/kbb/well-known/kbb-b2b-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kbb-b2b-security.txt
- group: agent
  href: https://artifacts.apis.io/kbb/well-known/kbb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kbb-well-known.yml
- group: other
  href: https://artifacts.apis.io/kbb/hosts/kbb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kbb-hosts.yml
- group: other
  href: https://artifacts.apis.io/kbb/vendors/kbb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kbb-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://b2b.kbb.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://b2b.kbb.com/privacy-statement/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.kbb.com/
- group: auth
  href: https://artifacts.apis.io/kbb/security/kbb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kbb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kbb.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kbb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kbb.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/enovaauto/kbb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kelley-blue-book
- group: company
  title: ''
  type: Blog
  url: https://b2b.kbb.com/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://b2b.kbb.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.isitdownrightnow.com/kbb.com.html
- group: other
  title: ''
  type: X
  url: https://x.com/KelleyBlueBook
- group: commercial
  href: https://artifacts.apis.io/kbb/plans/kbb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kbb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kbb/rate-limits/kbb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kbb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kbb/finops/kbb-finops.yml
  title: ''
  type: FinOps
  url: finops/kbb-finops.yml
coverage:
  checked: '2026-12-09'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developer.kbb.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Kelley Blue Book (KBB) is the vehicle valuation and automotive information platform trusted by consumers, dealers, lenders, and OEMs since 1926. KBB provides REST APIs for new and used car values, pricing data, vehicle specifications, expert and consumer ratings, cost-of-ownership projections, fuel cost calculations, and dealer trade-in tools. The InfoDriver Web Service (IDWS) 4.0 delivers JSON over HTTPS authenticated via API key, and is licensed to B2B partners including automotive dealers, lenders, fleet operators, and industry data consumers. Values are updated twice monthly to reflect current market conditions.
finops:
- has_sources: false
  method: generated
  name: Kelley Blue Book Finops
  primary_unit: ''
  service_category: ''
  slug: kbb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kbb.png
layout: provider
modified: '2026-06-13'
name: Kelley Blue Book
nav: Providers
network: true
overview: 'Kelley Blue Book is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Vehicle Valuation, Car Pricing, Trade-In, and Vehicle Data.


  Kelley Blue Book''s developer surface includes API reference, documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Kelley Blue Book Plans Pricing
  plan_count: 3
  slug: kbb-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Kelley Blue Book Rate Limits
  slug: kbb-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 21.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 89.3
    operational_transparency: 35.7
  previous_composite: 22.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kbb/kbb-2026-06-20T183932.png
security:
- kind: domain-security
  name: Kelley Blue Book Domain Security
  slug: kbb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kbb
tags:
- Automotive
- Vehicle Valuation
- Car Pricing
- Trade-In
- Vehicle Data
- Dealer Tools
website: https://www.kbb.com/
---
