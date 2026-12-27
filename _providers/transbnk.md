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
  url: https://www.tbx.co.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apihub.trusthub.in/
- group: start
  title: ''
  type: Login
  url: https://trusthub.in/login
- group: company
  title: ''
  type: Blog
  url: https://www.tbx.co.in/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.tbx.co.in/contact-us
- group: company
  title: ''
  type: About
  url: https://www.tbx.co.in/about-us
- group: company
  title: ''
  type: News
  url: https://www.tbx.co.in/news-and-media
- group: auth
  href: https://artifacts.apis.io/transbnk/security/transbnk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transbnk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/transbnk/llms/transbnk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transbnk-llms.txt
created: '2026-07-17'
description: 'TransBnk — rebranded as TBX — is an Indian open-finance and transaction-banking infrastructure company founded in 2022 and headquartered in Mumbai. It gives banks, enterprises, fintechs, corporates, and NBFCs the platforms, APIs, and connected workflows behind corporate banking: mandate management, escrow flows, virtual accounts, reconciliation, lending acceleration, and cash and treasury management. TransBnk reports partnerships with 25+ banks, 200+ APIs extended, 100+ BFSI clients, and 50M+ transactions processed. Products include TxB Hub (transaction banking), TrustHub (core banking and escrow), and the API Hub integration surface. The company is backed by Bessemer Venture Partners, 8i Ventures, and Accion Venture Lab.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transbnk.png
layout: provider
modified: '2026-07-21'
name: Transbnk
nav: Providers
network: true
overview: 'Transbnk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Transaction Banking, Corporate Banking, and Open Finance.


  Transbnk''s developer surface includes engineering blog, support, product news, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.4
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
screenshot: https://apis.io/screenshots/transbnk/transbnk-2026-09-02T164117.png
security:
- kind: domain-security
  name: Transbnk Domain Security
  slug: transbnk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transbnk
tags:
- Company
- Fintech
- Transaction Banking
- Corporate Banking
- Open Finance
- Embedded Finance
- Escrow
- Payments
- Banking Infrastructure
- India
- Banking
- Treasury
website: https://www.tbx.co.in/
---
