---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: documented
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
  score: 2.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Weis Markets Vendor Integration API enables supplier and vendor partners to exchange purchase orders, invoices, item management data, and vendor contact information electronically. The platform us
  name: Weis Markets Vendor Integration API
  slug: vendor-integration-api
- description: The Weis Markets Loyalty Rewards API supports the Weis Rewards program, enabling digital loyalty card management, points accumulation, personalized offers, and integration with third-party platforms i
  name: Weis Markets Loyalty Rewards API
  slug: loyalty-rewards-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/weis-markets/json-ld/weis-markets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weis-markets-context.jsonld
- group: other
  href: https://artifacts.apis.io/weis-markets/hosts/weis-markets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weis-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/weis-markets/vendors/weis-markets-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weis-markets-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/weis-markets/plans/weis-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weis-markets-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weis-markets/rate-limits/weis-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weis-markets-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weis-markets/finops/weis-markets-finops.yml
  title: ''
  type: FinOps
  url: finops/weis-markets-finops.yml
- group: auth
  href: https://artifacts.apis.io/weis-markets/security/weis-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weis-markets-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weis-markets
- group: company
  title: ''
  type: Website
  url: https://www.weismarkets.com
- group: start
  title: ''
  type: VendorPortal
  url: https://weismarkets.streamcollab.com/
- group: other
  title: ''
  type: MobileApp
  url: https://www.weismarkets.com/wendys-app
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/weis-markets
- group: design
  href: https://artifacts.apis.io/weis-markets/json-ld/weis-markets-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/weis-markets-context.jsonld
- group: design
  href: https://artifacts.apis.io/weis-markets/vocabulary/weis-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weis-markets-vocabulary.yml
description: Weis Markets is a regional supermarket chain operating grocery stores in the mid-Atlantic United States, with 197 store locations across Pennsylvania, Maryland, Delaware, New Jersey, New York, Virginia, and West Virginia. The company operates a digital commerce platform, loyalty rewards program (Weis Rewards), mobile app, and vendor/supplier integration ecosystem using EDI and supply chain APIs. Weis Markets uses Toshiba ELERA commerce platform for unified in-store and online commerce.
examples:
- key_count: 2
  name: Weis Markets Vendor Purchase Order Example
  slug: weis-markets-vendor-purchase-order-example
finops:
- has_sources: false
  method: generated
  name: Weis Markets Finops
  primary_unit: request
  service_category: API
  slug: weis-markets-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weis-markets.png
jsonld:
- class_count: 6
  name: Weis Markets Context
  property_count: 23
  slug: weis-markets-context
layout: provider
modified: '2026-05-03'
name: Weis Markets
nav: Providers
network: true
overview: 'Weis Markets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000.


  The Weis Markets catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: Weis Markets Plans Pricing
  plan_count: 3
  slug: weis-markets-plans-pricing
press:
- date: ''
  title: WEIS MARKETS REPORTS FOURTH QUARTER AND ...
  url: https://www.prnewswire.com/news-releases/weis-markets-reports-fourth-quarter-and-fiscal-year-2025-results-302712905.html
- date: ''
  title: WEIS MARKETS, INC_December 27, 2025
  url: https://www.sec.gov/Archives/edgar/data/105418/000010541826000024/wmk-20251227x10k.htm
- date: ''
  title: Weis Markets ensures product freshness with AI
  url: https://chainstoreage.com/weis-markets-ensures-product-freshness-ai
- date: ''
  title: Weis Markets partners with Cognira to enhance promotion ...
  url: https://cognira.com/news/weis-markets-partners-with-cognira-to-enhance-promotion-efficiency-and-results/
- date: ''
  title: Weis Markets Partners With Cognira to Enhance Promotion ...
  url: https://www.businesswire.com/news/home/20251001115503/en/Weis-Markets-Partners-With-Cognira-to-Enhance-Promotion-Efficiency-and-Results
random_paper: 4
rate_limits:
- limit_count: 5
  name: Weis Markets Rate Limits
  slug: weis-markets-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 25.2
    developer_ergonomics: 18.6
    discoverability: 42.9
    operational_transparency: 11.9
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weis-markets/weis-markets-2026-10-11T194631.png
security:
- kind: domain-security
  name: Weis Markets Domain Security
  slug: weis-markets-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weis-markets
tags:
- Fortune 1000
website: https://www.weismarkets.com
---
