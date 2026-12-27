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
- group: company
  title: ''
  type: Website
  url: https://thrivemarket.com/
- group: company
  title: ''
  type: About
  url: https://thrivemarket.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://thrivemarket.com/blog
- group: operate
  title: ''
  type: Support
  url: https://thrivemarket.com/faq/index/contactus
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.thrivemarket.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://thrivemarket.com/join
- group: start
  title: ''
  type: Login
  url: https://thrivemarket.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thrivemarket.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thrivemarket.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThriveMarket
- group: agent
  href: https://artifacts.apis.io/thrive-market/llms/thrive-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thrive-market-llms.txt
- group: auth
  href: https://artifacts.apis.io/thrive-market/security/thrive-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrive-market-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/thrive-market/terms/thrive-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thrive-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thrive-market/privacy/thrive-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thrive-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thrive-market/eligibility/thrive-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thrive-market-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thrive-market/ai-preferences/thrive-market-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thrive-market-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thrive-market/data-license/thrive-market-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thrive-market-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Thrive Market is a direct-to-consumer grocery retailer with no developer program at all — developer.thrivemarket.com and developers.thrivemarket.com are NXDOMAIN, and its own 2,785-entry llms.txt, which indexes the entire public site, contains zero occurrences of "API", "developer", "SDK" or "webhook"; api.thrivemarket.com is the mobile/web app backend and returns the same NotFoundHttpException JSON for every path including a control path, so no spec is exposed there.
  evidence:
  - status: 200
    url: https://thrivemarket.com/llms.txt
  - status: 0
    url: https://developers.thrivemarket.com/
  - status: 200
    url: https://api.thrivemarket.com/openapi.json
  - status: 200
    url: https://api.thrivemarket.com/kin-control-9931
  - status: 200
    url: https://thrivemarket.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Thrive Market is a membership-based online grocery retailer headquartered in Marina del Rey, California, selling organic and natural food, pantry staples, frozen meat and seafood, beauty and personal care, baby, pet and household products directly to consumers across the United States. Members pay an annual or monthly fee in exchange for below-retail pricing, and the company operates its own Thrive Market private label alongside thousands of third-party brands. It filters its catalog by diet, ingredient, certification and social value, accepts EBT/SNAP for grocery purchases, and funds free memberships for lower-income families through its Thrive Gives program. Thrive Market is a direct-to-consumer commerce company: it ships a website and mobile apps to shoppers, but publishes no public developer program, API reference, or machine-readable API contract.'
image: https://img.thrivemarket.com/custom_assets/bee32e3256b3db07765c2a3881fc7da8.jpg
layout: provider
modified: '2026-08-05'
name: Thrive Market
nav: Providers
network: true
overview: 'Thrive Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Grocery, and Food and Beverage.


  Thrive Market''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thrive-market/thrive-market-2026-09-02T163630.png
security:
- kind: domain-security
  name: Thrive Market Domain Security
  slug: thrive-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thrive-market
tags:
- Company
- E-Commerce
- Retail
- Grocery
- Food and Beverage
- Consumer Goods
- Direct to Consumer
- Membership
- Health and Wellness
website: https://thrivemarket.com/
---
