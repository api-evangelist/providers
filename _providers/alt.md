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
  href: https://artifacts.apis.io/alt/security/alt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alt.xyz/
- group: company
  title: ''
  type: About
  url: https://alt.xyz/company
- group: company
  title: ''
  type: Blog
  url: https://alt.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://support.alt.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://support.alt.xyz/en/articles/9682168-alt-fees
- group: start
  title: ''
  type: SignUp
  url: https://alt.xyz/signup
- group: start
  title: ''
  type: Login
  url: https://alt.xyz/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alt.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alt.xyz/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onlyalt
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/alt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/altxyzofficial
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/alt-xyz
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/alt_stock/
- group: agent
  href: https://artifacts.apis.io/alt/llms/alt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alt-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alt/terms/alt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alt/privacy/alt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alt/eligibility/alt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alt-eligibility.yml
created: '2026-08-02'
description: 'Alt (alt.xyz) is an alternative-asset platform for high-value graded trading cards, founded by Leore Avidar, who previously co-founded the address and print API company Lob. Alt lets collectors and investors research, value, buy, sell, vault, and borrow against slabbed cards in one place, spanning baseball, basketball, football, hockey, soccer, golf, tennis, racing and combat-sports cards as well as Pokemon and other trading-card games. The platform combines a fixed-price marketplace, timed and "Liquid" auctions, an Instant Pricer, market-trend and research views, a physical vault in Delaware that removes sales tax from transactions, and card-backed lending. Its pricing engine, Alt Value, is a machine-learning model tuned by card-pricing specialists that produces a real-time value for every BGS, PSA and SGC card vaulted with Alt, and that value underwrites every trade, loan and product on the platform. Alt raised a $75M Series B in November 2021 led by Spearhead with Seven
  Seven Six and a group of professional athletes. Alt publishes no public developer program: there is no developer portal, API reference, OpenAPI definition, SDK, CLI, sandbox or self-service API signup. Its programmatic surface is the private backend behind the alt.xyz web and mobile applications (a FastAPI/GraphQL platform service, with the engineering organisation on GitHub as github.com/onlyalt), which integrates payment, identity-verification, authentication, lending-servicing and shipping vendors but is neither documented nor offered to third parties.'
image: https://alt.xyz/logo.svg
layout: provider
modified: '2026-08-02'
name: Alt
nav: Providers
network: true
overview: 'Alt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collectibles, Trading Cards, Sports Cards, and Alternative Assets.


  Alt''s developer surface includes engineering blog, support, pricing, signup flow, and 15 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alt/alt-2026-08-07T161246.png
security:
- kind: domain-security
  name: Alt Domain Security
  slug: alt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alt
tags:
- Company
- Collectibles
- Trading Cards
- Sports Cards
- Alternative Assets
- Marketplace
- Auctions
- Asset Valuation
- Machine Learning
- Lending
- Fintech
- E-Commerce
website: https://alt.xyz/
---
