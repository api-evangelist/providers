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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Gruns platform providing queries and mutations for private market securities data.
  name: Gruns GraphQL API
  slug: gruns-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gruns/llms/gruns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gruns-llms.txt
- group: agent
  href: https://artifacts.apis.io/gruns/well-known/gruns-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gruns-well-known.yml
- group: other
  href: https://artifacts.apis.io/gruns/hosts/gruns-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gruns-hosts.yml
- group: other
  href: https://artifacts.apis.io/gruns/vendors/gruns-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gruns-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gruns.co/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://gruns.co/pages/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gruns.co/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gruns.co/blogs/news
- group: start
  title: ''
  type: Login
  url: https://gruns.co/a/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/gruns/security/gruns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gruns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gruns.co/
- group: other
  title: ''
  type: Image
  url: http://gruns.co/cdn/shop/files/SocialShare.jpg?v=1730989824
created: '2026-12-02'
description: Gruns is a private company offering a platform for trading and managing private market securities. The website provides stock information, investor news, and tools for buying and selling Gruns stock. It includes sections such as a news blog, privacy policy, terms of service, support center, and sign‑up page. The site is built on Shopify and serves a US‑based audience interested in private equity and secondary market investments.
image: http://gruns.co/cdn/shop/files/SocialShare.jpg?v=1730989824
layout: provider
modified: '2026-12-02'
name: Gruns
nav: Providers
network: true
overview: 'Gruns is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Private Equity, Trading Platform, Shopify, and US.


  Gruns'' developer surface includes support and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 20.6
      score: 11.2
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gruns/gruns-2026-12-08T213455.png
security:
- kind: domain-security
  name: Gruns Domain Security
  slug: gruns-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gruns
tags:
- Finance
- Private Equity
- Trading Platform
- Shopify
- US
website: https://gruns.co/
---
