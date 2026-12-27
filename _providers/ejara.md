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
  type: Blog
  url: https://ejara.io/blog/
- group: company
  title: ''
  type: Website
  url: https://www.ejara.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EjaraApp
- group: operate
  title: ''
  type: Support
  url: https://ejara.io/en/help-center
- group: start
  title: ''
  type: SignUp
  url: https://www.ejara.io/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ejara.io/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ejara.io/politique-de-confidentialite
- group: auth
  href: https://artifacts.apis.io/ejara/security/ejara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ejara-domain-security.yml
created: '2026-07-17'
description: Ejara is a Cameroon-based, regulated fintech platform giving people across Francophone Africa and its diaspora access to digital savings and investment products through a mobile app. Founded in 2020 in Douala by Nelly Chatue-Diop, Baptiste Andrieux, and Tierno Tall, Ejara lets users save from as little as 1,000 CFA francs in BEAC-guaranteed savings plans earning up to 5% annual interest, and buy, sell, and self-custody cryptocurrencies such as Bitcoin, Ethereum, and stablecoins using blockchain-based non-custodial wallets. The company is licensed by COSUMAF in the CEMAC zone (SGP-06/2021) and registered with France's Autorite des marches financiers (AMF-E2022-056), and raised an $8M Series A led by Anthemis and Dragonfly. Ejara operates as a consumer mobile application on iOS and Android rather than a public API provider; this profile tracks its developer surface, including open-source blockchain libraries on GitHub, for the API Evangelist network.
image: https://www.ejara.io/favicon.png
layout: provider
modified: '2026-10-06'
name: Ejara
nav: Providers
network: true
overview: 'Ejara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Savings, and Investing.


  Ejara''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.11
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - cameroon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/ejara/ejara-2026-07-25T213025.png
security:
- kind: domain-security
  name: Ejara Domain Security
  slug: ejara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ejara
tags:
- Company
- Fintech
- Cryptocurrency
- Savings
- Investing
- Blockchain
- Mobile Banking
- Africa
- Financial Services
website: https://www.ejara.io
---
