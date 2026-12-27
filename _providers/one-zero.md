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
- group: agent
  href: https://artifacts.apis.io/one-zero/llms/one-zero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-zero-llms.txt
- group: auth
  href: https://artifacts.apis.io/one-zero/security/one-zero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-zero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onezerobank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.onezerobank.com/lp/one_zero_dev_portal/
- group: company
  title: ''
  type: Blog
  url: https://www.onezerobank.com/blog
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/one-zero-stock
created: '2026-08-26'
description: 'ONE ZERO Digital Bank Ltd. is Israel''s first newly licensed bank in more than four decades - a branchless, mobile-first digital bank founded in 2019 by Prof. Amnon Shashua (co-founder of Mobileye), chaired by Shuki Oren and led by CEO Gal Bar Dea, which received its banking licence from the Bank of Israel and opened to the public in 2022. It markets AI-assisted "private banking for everyone": current accounts, deposits, consumer credit, multi-currency and foreign-exchange services and investment products, delivered through the ONE ZERO mobile app with a mix of an AI personal banker and human bankers. The bank has raised roughly $342M in private capital, most recently a $100M later-stage round in October 2023, and its shares change hands on private secondary marketplaces including Hiive and Nasdaq Private Market. ONE ZERO publishes an Open Banking APIs developer landing page, consistent with Israel''s Financial Information Service Law, 5781-2021, under which access to bank
  account APIs is granted to regulator-licensed financial information service providers rather than to the general public.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-26'
name: ONE ZERO Digital Bank
nav: Providers
network: true
overview: 'ONE ZERO Digital Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Fintech, Digital Bank, and Open Banking.


  ONE ZERO Digital Bank''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/one-zero/one-zero-2026-09-02T150845.png
security:
- kind: domain-security
  name: ONE ZERO Digital Bank Domain Security
  slug: one-zero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: one-zero
tags:
- Banking
- Financial Services
- Fintech
- Digital Bank
- Open Banking
- Consumer Finance
- Israel
- Company
website: https://www.onezerobank.com/
---
