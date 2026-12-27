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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Copper Cow Coffee e‑commerce platform.
  name: Copper Cow Coffee API
  slug: copper-cow-coffee-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/copper-cow-coffee/llms/copper-cow-coffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copper-cow-coffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/copper-cow-coffee/well-known/copper-cow-coffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copper-cow-coffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/copper-cow-coffee/hosts/copper-cow-coffee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/copper-cow-coffee-hosts.yml
- group: other
  href: https://artifacts.apis.io/copper-cow-coffee/vendors/copper-cow-coffee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/copper-cow-coffee-vendors.yml
- group: auth
  href: https://artifacts.apis.io/copper-cow-coffee/security/copper-cow-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copper-cow-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coppercowcoffee.com/
- group: company
  title: ''
  type: AboutUs
  url: https://coppercowcoffee.com/pages/our-story
- group: company
  title: ''
  type: Blog
  url: https://coppercowcoffee.com/blogs/blog-posts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coppercowcoffee.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coppercowcoffee.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/copper-cow-coffee/terms/copper-cow-coffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copper-cow-coffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copper-cow-coffee/privacy/copper-cow-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copper-cow-coffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copper-cow-coffee/eligibility/copper-cow-coffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copper-cow-coffee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/copper-cow-coffee/ai-preferences/copper-cow-coffee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/copper-cow-coffee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/copper-cow-coffee/data-license/copper-cow-coffee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/copper-cow-coffee-data-license.yml
created: '2026-10-10'
description: Copper Cow Coffee is a specialty Vietnamese coffee brand founded by Debbie, a Vietnamese‑Californian entrepreneur. The company sources climate‑resilient beans from Vietnam’s first organic‑certified farms, pays farmers double market rates, and blends coffee with real herbs and spices for unique flavors. Their e‑commerce store offers coffee, creamers, seasonal flavors, and subscription plans, emphasizing sustainability, zero‑fake ingredients, and AAPI woman‑owned leadership.
image: http://coppercowcoffee.com/cdn/shop/files/CCC-SocialSharing-Preview_5e0a5cbf-326a-4480-a685-6195a625d4e3.png?v=1631562010
layout: provider
modified: '2026-10-10'
name: Copper Cow Coffee
nav: Providers
network: true
overview: 'Copper Cow Coffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, E-Commerce, Sustainability, and Vietnamese.


  Copper Cow Coffee''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/copper-cow-coffee/copper-cow-coffee-2026-11-03T125315.png
security:
- kind: domain-security
  name: Copper Cow Coffee Domain Security
  slug: copper-cow-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: copper-cow-coffee
tags:
- Company
- Coffee
- E-Commerce
- Sustainability
- Vietnamese
website: https://coppercowcoffee.com/
---
