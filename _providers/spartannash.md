---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/spartannash/security/spartannash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spartannash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spartannash.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spartannash.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spartannash
- group: operate
  title: ''
  type: Support
  url: https://www.spartannash.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spartannash.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spartannash.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpartanNash-Company
- group: agent
  href: https://artifacts.apis.io/spartannash/llms/spartannash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spartannash-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spartannash/terms/spartannash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spartannash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spartannash/privacy/spartannash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spartannash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spartannash/eligibility/spartannash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spartannash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spartannash/ai-preferences/spartannash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spartannash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spartannash/data-license/spartannash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spartannash-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: SpartanNash publishes no developer surface at all — there is no developer. or api. subdomain (both fail DNS), every spec path on the corporate host 404s, the vendor-integration page now 301s to the C&S Wholesale Grocers parent site where supplier onboarding is EDI-only, and the SpartanNash GitHub orgs hold one 2016 JavaScript widget between them.
  evidence:
  - status: 0
    url: https://api.spartannash.com/openapi.json
  - status: 0
    url: https://developer.spartannash.com/openapi.json
  - status: 404
    url: https://www.spartannash.com/openapi.json
  - status: 404
    url: https://www.spartannash.com/.well-known/api-catalog
  - status: 301
    url: https://www.spartannash.com/wholesale/vendor/
  - status: 200
    url: https://www.spartannash.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/SpartanNash/repos
  reason: no-developer-program
  state: none
created: '2026-07-22'
description: SpartanNash is a Byron Center, Michigan food solutions company that operates as both a wholesale grocery distributor and a retail grocer. Its wholesale segment supplies roughly 2,100 independent retail locations, national accounts and e-commerce partners from a network of distribution centers, and through its MDV business it is the leading distributor of grocery products to United States military commissaries and exchanges worldwide. Its retail segment operates roughly 200 corporate-owned supermarkets under banners including Family Fare, Martin's Super Markets, D&W Fresh Market, VG's Grocery, Dan's Supermarket, Family Fresh Market, Needler's Fresh Market, Fresh City Market, Forest Hills Foods and Supermercado Nuestra Familia, alongside pharmacy and fuel centers. Formed by the 2013 merger of Spartan Stores and Nash Finch, the company traded on Nasdaq as SPTN until C&S Wholesale Grocers completed its acquisition of SpartanNash on September 22, 2025; SpartanNash now operates as
  part of C&S and its corporate web properties are progressively being folded into cswg.com. SpartanNash publishes no public developer program, API documentation or machine-readable API contract; supplier and customer system integration is transacted over EDI through trading-partner onboarding rather than a public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spartannash.png
layout: provider
modified: '2026-08-26'
name: SpartanNash
nav: Providers
network: true
overview: 'SpartanNash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Grocery, Food Distribution, Wholesale, and Retail.


  SpartanNash''s developer surface includes engineering blog, support, and 12 more developer resources.'
press:
- date: ''
  title: SpartanNash Bolsters Fresh Departments Using Artificial ...
  url: http://www.b2i.us/profiles/investor/NewsPrint.asp?b=1679&ID=114515&m=rl&v=2
- date: ''
  title: SpartanNash Welcomes Binu Varghese as Vice President ...
  url: https://corporate.spartannash.com/2023-05-02-SpartanNash-Welcomes-Binu-Varghese-as-Vice-President,-Applications-and-Data
- date: ''
  title: SpartanNash dials up its tech talent efforts
  url: https://www.grocerydive.com/news/spartannash-technology-labor-workers/728278/
- date: ''
  title: SpartanNash Leveraging AI Technology to Predict ...
  url: https://www.prnewswire.com/news-releases/spartannash-leveraging-ai-technology-to-predict-shopper-demand-decrease-waste-301918073.html
- date: ''
  title: SpartanNash to Test AI-Powered Inventory Technology
  url: https://www.specialtyfood.com/news-media/news-features/specialty-food-news/spartannash-to-test-ai-powered-inventory-technology/
random_paper: 27
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spartannash/spartannash-2026-09-02T160340.png
security:
- kind: domain-security
  name: SpartanNash Domain Security
  slug: spartannash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spartannash
tags:
- Fortune 500
- Grocery
- Food Distribution
- Wholesale
- Retail
- Supply Chain
- Military Commissary
- Logistics
- Consumer Goods
- Michigan
website: https://www.spartannash.com/
---
