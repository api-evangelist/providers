---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.tradedepot.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradedepot
- group: company
  title: ''
  type: Blog
  url: https://www.tradedepot.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradedepot.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradedepot.co/privacy
- group: build
  href: https://artifacts.apis.io/tradedepot/packages/tradedepot-packages.yml
  title: ''
  type: Packages
  url: packages/tradedepot-packages.yml
- group: build
  href: https://artifacts.apis.io/tradedepot/packages/tradedepot-packages.yml
  title: ''
  type: SDKs
  url: packages/tradedepot-packages.yml
- group: auth
  href: https://artifacts.apis.io/tradedepot/authentication/tradedepot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradedepot-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tradedepot/llms/tradedepot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradedepot-llms.txt
- group: auth
  href: https://artifacts.apis.io/tradedepot/security/tradedepot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradedepot-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tradedepot/terms/tradedepot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradedepot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradedepot/privacy/tradedepot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradedepot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradedepot/eligibility/tradedepot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradedepot-eligibility.yml
created: '2026-07-17'
description: TradeDepot is a Lagos-based B2B commerce and distribution platform that connects consumer-goods brands and distributors with neighborhood retailers across Africa. Its ShopTopUp platform lets small retailers order and pay for inventory, and its first-party developer surface is a set of ShopTopUp "Agent/Shop Checkout" mobile SDKs (Android, React Native, Cordova) published under github.com/tradedepot and npm, initialized with partner API keys. TradeDepot publishes no public REST API, developer portal, or API documentation. Backed by Partech.
image: https://www.tradedepot.co/logo512.png
layout: provider
modified: '2026-07-21'
name: TradeDepot
nav: Providers
network: true
overview: 'TradeDepot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, B2B Commerce, Retail Distribution, and Consumer Packaged Goods.


  TradeDepot''s developer surface includes engineering blog, authentication, and 11 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.02
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradedepot/tradedepot-2026-09-02T164052.png
security:
- kind: authentication
  name: TradeDepot Authentication
  slug: tradedepot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TradeDepot Domain Security
  slug: tradedepot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tradedepot
tags:
- Company
- Applicative Saas
- B2B Commerce
- Retail Distribution
- Consumer Packaged Goods
- E-Commerce
- Mobile SDKs
- Africa
- Nigeria
website: https://www.tradedepot.co/
---
