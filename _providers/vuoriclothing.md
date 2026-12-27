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
  type: Website
  url: https://vuoriclothing.com
- group: operate
  title: ''
  type: Support
  url: https://help.vuoriclothing.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.vuoriclothing.com/
- group: company
  title: ''
  type: Blog
  url: https://vuoriclothing.com/blogs/vuori
- group: start
  title: ''
  type: Login
  url: https://vuoriclothing.com/account/login
- group: start
  title: ''
  type: SignUp
  url: https://vuoriclothing.com/account/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vuoriclothing.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vuoriclothing.com/pages/terms-of-use
- group: auth
  href: https://artifacts.apis.io/vuoriclothing/well-known/vuoriclothing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vuoriclothing-security.txt
- group: agent
  href: https://artifacts.apis.io/vuoriclothing/well-known/vuoriclothing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vuoriclothing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vuoriclothing/security/vuoriclothing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vuoriclothing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vuoriclothing/security/vuoriclothing-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vuoriclothing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vuoriclothing/security/vuoriclothing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vuoriclothing-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vuoriclothing/terms/vuoriclothing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vuoriclothing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vuoriclothing/privacy/vuoriclothing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vuoriclothing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vuoriclothing/eligibility/vuoriclothing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vuoriclothing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vuoriclothing/ai-preferences/vuoriclothing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vuoriclothing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vuoriclothing/data-license/vuoriclothing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vuoriclothing-data-license.yml
created: '2026-07-17'
description: Vuori is a California-based performance athletic apparel and activewear brand founded in 2015 in Encinitas, offering men's and women's clothing built for training, running, yoga, and everyday wear. The direct-to-consumer business runs on a Shopify storefront at vuoriclothing.com plus a growing retail footprint, and is a portfolio company of Norwest Venture Partners (and later SoftBank Vision Fund). Vuori publishes no public developer API or developer portal; it exposes a consumer web/mobile storefront, a help center, and a brand blog. This API Evangelist profile captures the company's real public web surface — its security.txt vulnerability-disclosure contact, domain-security posture, and customer-facing pages — rather than a developer program, which does not exist.
image: https://vuoriclothing.com/cdn/shop/files/vuori-logo.png
layout: provider
modified: '2026-07-21'
name: Vuori
nav: Providers
network: true
overview: 'Vuori is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Activewear, Athletic Clothing, and Retail.


  Vuori''s developer surface includes support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vuoriclothing/vuoriclothing-2026-09-02T170341.png
security:
- kind: domain-security
  name: Vuori Domain Security
  slug: vuoriclothing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vuori Vulnerability Disclosure
  slug: vuoriclothing-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vuoriclothing
tags:
- Company
- Apparel
- Activewear
- Athletic Clothing
- Retail
- E-Commerce
- Direct to Consumer
- Shopify
- Consumer Brand
website: https://vuoriclothing.com
---
