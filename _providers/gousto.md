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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gousto.co.uk/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gousto.co.uk/blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.gousto.co.uk
- group: start
  title: ''
  type: SignUp
  url: https://www.gousto.co.uk/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gousto.co.uk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gousto.co.uk/privacy-and-cookies-policies
- group: company
  title: ''
  type: Blog
  url: https://medium.com/gousto-engineering-techbrunch
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gousto
- group: auth
  href: https://artifacts.apis.io/gousto/well-known/gousto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gousto-security.txt
- group: agent
  href: https://artifacts.apis.io/gousto/well-known/gousto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gousto-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gousto/security/gousto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gousto-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.google.com/document/d/e/2PACX-1vTxhKb1GafHumjGIgtpx0ZbWyqmBsDUNC_xXaVrg0Mc8n6dGlDSN9l8PjjFeuwur2peLYoR5mDDUuvr/pub
- group: auth
  href: https://artifacts.apis.io/gousto/security/gousto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gousto-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gousto/terms/gousto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gousto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gousto/privacy/gousto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gousto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gousto/eligibility/gousto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gousto-eligibility.yml
created: '2026-07-17'
description: Gousto is a British meal-kit retailer founded in 2012 by Timo Boldt and James Carter and headquartered in Shepherd's Bush, London. It delivers recipe boxes with pre-portioned fresh ingredients and step-by-step recipes to homes across the UK, using proprietary data science, ERP, courier-integration and warehouse-automation systems to run its subscription operation. A SoftBank Vision Fund portfolio company, Gousto does not publish a public developer API; this profile captures its public digital surface (website, engineering blog, GitHub organization, and coordinated vulnerability-disclosure program) for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gousto.png
layout: provider
modified: '2026-10-06'
name: Gousto
nav: Providers
network: true
overview: 'Gousto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Meal Kit, Food Delivery, and E-Commerce.


  Gousto''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gousto/gousto-2026-07-25T220135.png
security:
- kind: domain-security
  name: Gousto Domain Security
  slug: gousto-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gousto Vulnerability Disclosure
  slug: gousto-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gousto
tags:
- Company
- Consumer
- Meal Kit
- Food Delivery
- E-Commerce
- Subscription
- United Kingdom
website: https://www.gousto.co.uk
---
