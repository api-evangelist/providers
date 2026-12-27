---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.boldfit.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boldfit.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boldfit.com/policies/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://www.boldfit.com/account/login
- group: start
  title: ''
  type: SignUp
  url: https://www.boldfit.com/account/register
- group: operate
  title: ''
  type: Support
  url: https://www.boldfit.com/pages/contact-us
- group: agent
  href: https://artifacts.apis.io/boldfit/well-known/boldfit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boldfit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/boldfit/authentication/boldfit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boldfit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boldfit/scopes/boldfit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boldfit-scopes.yml
- group: auth
  href: https://artifacts.apis.io/boldfit/security/boldfit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boldfit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boldfit/terms/boldfit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boldfit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boldfit/privacy/boldfit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boldfit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boldfit/eligibility/boldfit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boldfit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boldfit/ai-preferences/boldfit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boldfit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boldfit/data-license/boldfit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boldfit-data-license.yml
created: '2026-07-17'
description: Boldfit is an Indian direct-to-consumer fitness and sportswear brand selling workout equipment (pull-up bars, resistance bands, massage guns, yoga mats and lifting gear), performance footwear (running, trekking, walking, cricket and badminton shoes) and athletic apparel for men and women. The brand positions itself around fitness and performance, partnering with athletes, and sells primarily to the Indian market through a Shopify-hosted online store at boldfit.com. It was surfaced as a portfolio company of Bessemer Venture Partners and added to the API Evangelist network. Boldfit does not run a public developer program or API; the only programmatic surface is the Shopify Customer Account OAuth 2.0 / OpenID Connect layer exposed on the storefront.
image: https://www.boldfit.com/cdn/shop/files/The_Flex_white-01.png?v=1761127506
layout: provider
modified: '2026-07-18'
name: Boldfit
nav: Providers
network: true
overview: 'Boldfit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Sportswear, and E-Commerce.


  Boldfit''s developer surface includes signup flow, support, authentication, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boldfit/boldfit-2026-08-07T162708.png
security:
- kind: authentication
  name: Boldfit Authentication
  slug: boldfit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Boldfit Domain Security
  slug: boldfit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boldfit
tags:
- Company
- Consumer
- Fitness
- Sportswear
- E-Commerce
- Retail
- Shopify
website: https://www.boldfit.com/
---
