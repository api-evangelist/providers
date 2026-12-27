---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.sealedair.com
- group: start
  title: Azure API Management developer portal (account required to view the API catalog)
  type: DeveloperPortal
  url: https://sit-developer.sealedair.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sealedair.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sealedair.com/resources?tab=blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sealedair.com/company/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sealed-air-corporation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/SealedAirCorp
- group: auth
  href: https://artifacts.apis.io/sealed-air/security/sealed-air-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sealed-air-domain-security.yml
- group: build
  href: https://artifacts.apis.io/sealed-air/packages/sealed-air-packages.yml
  title: ''
  type: Packages
  url: packages/sealed-air-packages.yml
- group: agent
  href: https://artifacts.apis.io/sealed-air/llms/sealed-air-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sealed-air-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sealed-air/plans/sealed-air-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sealed-air-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sealed-air/rate-limits/sealed-air-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sealed-air-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/sealed-air/privacy/sealed-air-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sealed-air-privacy-policy.yml
coverage:
  checked: '2026-08-28'
  detail: Sealed Air's production Azure API Management portal at developer.sealedair.com has never had its content published — every path returns the default 514-byte "content hasn't been published yet" placeholder — and the one portal that is published, sit-developer.sealedair.com ("We provide industry-leading APIs for Sealed Air"), shows nothing but Sign up / Sign In, with its developer-portal data API refusing anonymous listing of the API catalog.
  evidence:
  - status: 200
    url: https://sit-developer.sealedair.com/
  - status: 401
    url: https://sit-apim-manage.sealedair.com/subscriptions/000/resourceGroups/000/providers/Microsoft.ApiManagement/service/apim-sit-eus2-seeint-001/apis?api-version=2022-04-01-preview
  - status: 200
    url: https://developer.sealedair.com/apis
  - status: 401
    url: https://see-link-cloud-gateway-demo.digital.sealedair.com/V1/API
  - status: 404
    url: https://www.sealedair.com/llms.txt
  reason: partner-login
  state: gated
created: '2026-03-24'
description: Sealed Air Corporation (SEE) is a global packaging company headquartered in Charlotte, North Carolina, now privately held following its acquisition by Clayton, Dubilier & Rice. It designs and manufactures food packaging, protective packaging and automated packaging equipment under the Bubble Wrap, Cryovac, AutoBag, Liquibox and NexCel brands, and pairs them with digital services including SEE Smart Service Link for connected-equipment monitoring and prismiq for digital printing and smart packaging. Its developer surface is an Azure API Management program at developer.sealedair.com whose API catalog requires a portal account, so no public OpenAPI, reference or SDK is available to an unauthenticated integrator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sealed-air.png
layout: provider
modified: '2026-08-28'
name: Sealed Air
nav: Providers
network: true
overview: 'Sealed Air is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Packaging, Food Packaging, Protective Packaging, and Manufacturing.


  Sealed Air''s developer surface includes support, engineering blog, YouTube channel, and 10 more developer resources.'
plans:
- name: Sealed Air Plans Pricing
  plan_count: 0
  slug: sealed-air-plans-pricing
press:
- date: ''
  title: Sealed Air Announces Expiration of "Go-Shop" Period
  url: https://www.prnewswire.com/news-releases/sealed-air-announces-expiration-of-go-shop-period-302644234.html
- date: ''
  title: 'Research Update: Sealed Air Corp. Placed On Credi'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3481462
- date: ''
  title: Sealed Air Announces Completion of Acquisition by CD&R
  url: https://www.prnewswire.com/news-releases/sealed-air-announces-completion-of-acquisition-by-cdr-302738274.html
- date: ''
  title: Sealed Air Acquires Assets from Intellibot Robotics
  url: https://ir.sealedair.com/node/11006/pdf
- date: ''
  title: Are You Ready for Intelligent Automation Solutions?
  url: https://www.sealedair.com/uk/resources/blog/automated-ecommerce-fulfillment-services-solution
random_paper: 23
rate_limits:
- limit_count: 0
  name: Sealed Air Rate Limits
  slug: sealed-air-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sealed-air/sealed-air-2026-10-11T125621.png
security:
- kind: domain-security
  name: Sealed Air Domain Security
  slug: sealed-air-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sealed-air
tags:
- Fortune 500
- Packaging
- Food Packaging
- Protective Packaging
- Manufacturing
- Industrial Automation
- Materials
- Smart Packaging
website: https://www.sealedair.com
---
