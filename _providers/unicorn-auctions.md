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
  href: https://artifacts.apis.io/unicorn-auctions/security/unicorn-auctions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unicorn-auctions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unicornauctions.com/
- group: operate
  title: ''
  type: Support
  url: https://help.unicornauctions.com/
- group: company
  title: ''
  type: Blog
  url: https://www.unicornauctions.com/unicorn-review
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unicorn-auctions
- group: start
  title: ''
  type: SignUp
  url: https://www.unicornauctions.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.unicornauctions.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unicornauctions.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unicornauctions.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.unicornauctions.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unicorn-auctions-llc
- group: agent
  href: https://artifacts.apis.io/unicorn-auctions/llms/unicorn-auctions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unicorn-auctions-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unicorn-auctions/terms/unicorn-auctions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unicorn-auctions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unicorn-auctions/privacy/unicorn-auctions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unicorn-auctions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unicorn-auctions/eligibility/unicorn-auctions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unicorn-auctions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unicorn-auctions/ai-preferences/unicorn-auctions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unicorn-auctions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unicorn-auctions/data-license/unicorn-auctions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unicorn-auctions-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Unicorn Auctions ships only end-user products - a Next.js bidding site and iOS/Android apps - and publishes nothing for developers: no /developers, /developer or /api-docs page exists, its GitHub organization has zero public repositories, no first-party SDK is on any registry, and the private Rails backend at api.unicornauctions.com answers 404 on every documentation and contract path while robots.txt explicitly disallows /api/.'
  evidence:
  - status: 404
    url: https://www.unicornauctions.com/developers
  - status: 404
    url: https://www.unicornauctions.com/openapi.json
  - status: 404
    url: https://api.unicornauctions.com/openapi.json
  - status: 404
    url: https://api.unicornauctions.com/graphql
  - status: 404
    url: https://www.unicornauctions.com/.well-known/agent-card.json
  - status: 404
    url: https://www.unicornauctions.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/unicorn-auctions/repos
  - status: 404
    url: https://registry.npmjs.org/unicorn-auctions
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: 'Unicorn Auctions is a Chicago-based online auction marketplace for rare spirits and fine wine, founded in 2019 by A.J. Heindel, Cody Modeer and Phil Mikhaylov out of the city''s restaurant and bar trade. Every lot is sold on consignment: Unicorn authenticates, appraises, photographs and digitizes each bottle before listing it in one to three weekly online auctions that can carry several thousand lots spanning bourbon, scotch, Japanese whisky, tequila, agave spirits and wine. The company also runs a bonded vault storage service for collectors, and publishes The Unicorn Review, an editorial and auction-intelligence blog. Bidding is entirely digital, through the web platform and native iOS and Android apps. Unicorn Auctions publishes no public developer program - no OpenAPI, SDK, webhook catalog or developer portal - and the api.unicornauctions.com backend that serves its own clients is private, undocumented and disallowed in robots.txt.'
image: https://www.unicornauctions.com/images/brand/apple-touch-icon-180x180.png
layout: provider
modified: '2026-09-02'
name: Unicorn Auctions
nav: Providers
network: true
overview: 'Unicorn Auctions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Marketplace, E-Commerce, and Collectibles.


  Unicorn Auctions'' developer surface includes support, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unicorn-auctions/unicorn-auctions-2026-10-11T131417.png
security:
- kind: domain-security
  name: Unicorn Auctions Domain Security
  slug: unicorn-auctions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unicorn-auctions
tags:
- Company
- Auctions
- Marketplace
- E-Commerce
- Collectibles
- Wine
- Spirits
- Retail
- Consumer
website: https://www.unicornauctions.com/
---
