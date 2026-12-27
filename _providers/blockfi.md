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
  url: https://blockfi.com/
- group: company
  title: ''
  type: Blog
  url: https://blockfi.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://blockfi.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://blockfi.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blockfi.com/category/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blockfi.com/privacy/
- group: commercial
  title: ''
  type: Licenses
  url: https://blockfi.com/licenses/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/BlockFi
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/blockfi_stock/
- group: auth
  href: https://artifacts.apis.io/blockfi/security/blockfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockfi-domain-security.yml
- group: build
  href: https://artifacts.apis.io/blockfi/packages/blockfi-packages.yml
  title: ''
  type: Packages
  url: packages/blockfi-packages.yml
- group: design
  href: https://artifacts.apis.io/blockfi/conformance/blockfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockfi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blockfi/llms/blockfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockfi-llms.txt
- group: other
  href: https://artifacts.apis.io/blockfi/privacy/blockfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blockfi-privacy-policy.yml
coverage:
  checked: '2026-08-07'
  detail: BlockFi is a Chapter 11 wind-down estate, not an operating company - blockfi.com is a noindex WordPress notice site whose newest post is a 2025 distribution deadline, the historical api.blockfi.com host and every other developer, docs and app subdomain have been removed from DNS, and the company GitHub organization returns zero public repositories.
  evidence:
  - status: 200
    url: https://blockfi.com/
  - status: 404
    url: https://blockfi.com/openapi.json
  - status: 404
    url: https://blockfi.com/llms.txt
  - status: 404
    url: https://blockfi.com/.well-known/agent-card.json
  - status: 404
    url: https://blockfi.com/.well-known/security.txt
  - status: 404
    url: https://blockfi.com/developers
  - status: 200
    url: https://api.github.com/orgs/blockfi/repos
  reason: defunct
  state: none
created: '2026-08-07'
description: 'BlockFi was a Jersey City, New Jersey crypto-financial-services company founded in 2017 by Zac Prince and Flori Marquez that offered retail and institutional clients interest-bearing crypto accounts (the BlockFi Interest Account), USD loans collateralized by bitcoin and other digital assets, spot trading, and a bitcoin-rewards credit card, growing on a USD 350 million Series D in March 2021 that valued it at roughly USD 3 billion. The company filed for Chapter 11 bankruptcy protection in November 2022 in the wake of the FTX and Alameda Research collapse, and emerged in October 2023 not as an operating business but as a wind-down estate. Its customer web platform and mobile apps have been shut down, in-kind crypto distributions are administered through Coinbase and cash distributions through Kroll Restructuring Administration and Digital Disbursements, and blockfi.com is now a WordPress notice site carrying noindex/nofollow and dated estate updates rather than a product. There
  is no operating developer program: api.blockfi.com and every other developer, docs and app subdomain no longer resolve in DNS, the company GitHub organization holds zero public repositories, and no OpenAPI, GraphQL, AsyncAPI, MCP or agent-card document is served from any surviving BlockFi host.'
image: https://avatars.githubusercontent.com/u/38138582?v=4
layout: provider
modified: '2026-09-15'
name: BlockFi
nav: Providers
network: true
overview: 'BlockFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, Crypto Lending, and Financial Services.


  BlockFi''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blockfi/blockfi-2026-08-07T162629.png
security:
- kind: domain-security
  name: BlockFi Domain Security
  slug: blockfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blockfi
tags:
- Company
- Cryptocurrency
- Digital Assets
- Crypto Lending
- Financial Services
- Fintech
- Blockchain
- Bankruptcy Estate
- Defunct
- United States
website: https://blockfi.com/
---
