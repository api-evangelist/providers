---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - apis
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - finops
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
- description: AO Smith's iCOMM connected technology platform enables remote monitoring and control of compatible AO Smith water heaters through the A. O. Smith and iCOMM Connectivity mobile apps — tracking water an
  name: AO Smith iCOMM Connected Technology
  provenance: unpublished
  slug: ao-smith-icomm-connected-technology
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ao-smith/plans/ao-smith-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ao-smith-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ao-smith/rate-limits/ao-smith-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ao-smith-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ao-smith/finops/ao-smith-finops.yml
  title: ''
  type: FinOps
  url: finops/ao-smith-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.aosmith.com/
- group: auth
  href: https://artifacts.apis.io/ao-smith/security/ao-smith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ao-smith-domain-security.yml
- group: build
  href: https://artifacts.apis.io/ao-smith/packages/ao-smith-packages.yml
  title: ''
  type: Packages
  url: packages/ao-smith-packages.yml
- group: agent
  href: https://artifacts.apis.io/ao-smith/llms/ao-smith-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ao-smith-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/a-o-smith-corporation
- group: start
  title: ''
  type: Portal
  url: https://www.aosmith.com
- group: operate
  title: ''
  type: Support
  url: https://www.aosmith.com/about-us/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.aosmith.com/news.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aosmith.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aosmith.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ao-smith/terms/ao-smith-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ao-smith-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ao-smith/privacy/ao-smith-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ao-smith-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ao-smith/eligibility/ao-smith-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ao-smith-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ao-smith/ai-preferences/ao-smith-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ao-smith-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ao-smith/data-license/ao-smith-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ao-smith-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: A. O. Smith ships connected water heaters but no developer program — the iCOMM platform is an end-user mobile app whose only backend is an undocumented Apollo GraphQL endpoint with introspection disabled, and the Red Hat 3scale portal on A. O. Smith's own OpenShift cluster is a stock unconfigured install advertising nothing but 3scale's built-in "Echo API" demo.
  evidence:
  - status: 200
    url: https://r2.wh8.co/graphql
  - status: 200
    url: https://3scale.apps.aosmith-prod.hd1m.p1.openshiftapps.com/
  - status: 0
    url: https://api.aosmith.com/
  - status: 404
    url: https://www.aosmith.com/.well-known/api-catalog
  - status: 404
    url: https://www.hotwater.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-03-23'
description: 'A. O. Smith Corporation (NYSE: AOS) is a global manufacturer of residential and commercial water heaters, boilers, water treatment and air purification products, headquartered in Milwaukee, Wisconsin. Its connected-product line runs on the iCOMM platform, which lets homeowners and plumbing professionals monitor and control compatible water heaters — temperature, vacation mode, leak and maintenance alerts, energy-use history — from a mobile app. A. O. Smith operates no public developer program: there is no developer portal, API reference, OpenAPI, SDK or MCP server, and the iCOMM backend is an undocumented GraphQL endpoint reachable only by the mobile apps and by community clients that reverse-engineered it.'
finops:
- has_sources: false
  method: generated
  name: AO Smith Finops
  primary_unit: request
  service_category: API
  slug: ao-smith-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ao-smith.png
layout: provider
modified: '2026-09-02'
name: AO Smith
nav: Providers
network: true
overview: 'AO Smith publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include IoT, Manufacturing, Smart Home, Water Heaters, and Connected Products.


  AO Smith''s developer surface includes developer portal, support, engineering blog, and 15 more developer resources.'
plans:
- name: AO Smith Plans Pricing
  plan_count: 0
  slug: ao-smith-plans-pricing
press:
- date: ''
  title: Artificial Intelligence will redefine the marketing space
  url: https://www.exchange4media.com/digital-news/artificial-intelligence-will-redefine-the-marketing-space-143435.html
- date: ''
  title: A. O. Smith hires Chris Howe as new chief digital ...
  url: https://www.pmmag.com/articles/106872-a-o-smith-hires-chris-howe-as-new-chief-digital-information-officer
- date: ''
  title: A. O. Smith and The Water Council announce ... - Investor Relations
  url: https://investor.aosmith.com/node/17986/pdf
- date: ''
  title: 'A.O. Smith India on Instagram: "Innovation That Preserves ...'
  url: https://www.instagram.com/reel/DXZPysADbjW/
- date: ''
  title: The Water Council and A. O. Smith Kick Off 2018 Competition ...
  url: https://investor.aosmith.com/news-releases/news-release-details/water-council-and-o-smith-kick-2018-competition-supporting
random_paper: 2
rate_limits:
- limit_count: 0
  name: AO Smith Rate Limits
  slug: ao-smith-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ao-smith/ao-smith-2026-06-20T172035.png
security:
- kind: domain-security
  name: AO Smith Domain Security
  slug: ao-smith-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: ao-smith
tags:
- IoT
- Manufacturing
- Smart Home
- Water Heaters
- Connected Products
- Water Treatment
- Boilers
- Consumer Hardware
website: https://www.aosmith.com/
---
