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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/hometouch/security/hometouch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hometouch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myhometouch.com
- group: company
  title: ''
  type: Blog
  url: https://myhometouch.com/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://myhometouch.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://myhometouch.com/faqs
- group: start
  title: ''
  type: SignUp
  url: https://myhometouch.com/find-a-carer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myhometouch.com/managed-care-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myhometouch.com/privacy
- group: commercial
  href: https://artifacts.apis.io/hometouch/terms/hometouch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hometouch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hometouch/privacy/hometouch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hometouch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hometouch/eligibility/hometouch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hometouch-eligibility.yml
created: '2026-07-17'
description: HomeTouch (myhometouch.com) is a UK-based live-in home care marketplace founded in 2015 by Dr Jamie Wilson, a former NHS dementia specialist. The CQC-regulated service connects families with vetted professional carers for live-in, overnight, and visiting care, with a specialism in dementia and complex-needs support, hospital discharge, end-of-life, respite, and companionship care. Backed by 500 Global and other impact investors, HomeTouch operates a carer marketplace alongside a fully managed care service. The company publishes no public developer program or API; this profile tracks its identity, published web properties, and domain security posture for the API Evangelist network.
image: https://myhometouch.com/wp-content/uploads/2026/03/hometouch-og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.myhometouch.com over HTTP.
  name: HomeTouch MCP Server
  slug: hometouch
modified: '2026-07-19'
name: HomeTouch
nav: Providers
network: true
overview: 'HomeTouch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Elderly Care, and Dementia Care.


  HomeTouch''s developer surface includes engineering blog, pricing, support, signup flow, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hometouch/hometouch-2026-10-11T190359.png
security:
- kind: domain-security
  name: HomeTouch Domain Security
  slug: hometouch-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: hometouch
tags:
- Company
- Healthcare
- Home Care
- Elderly Care
- Dementia Care
- Care Marketplace
- United Kingdom
website: https://myhometouch.com
---
