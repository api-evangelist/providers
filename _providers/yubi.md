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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/yubi/security/yubi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yubi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yubi/security/yubi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yubi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.go-yubi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.go-yubi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.go-yubi.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.go-yubi.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.go-yubi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.go-yubi.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.go-yubi.com/
- group: agent
  href: https://artifacts.apis.io/yubi/llms/yubi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yubi-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/go-yubi/
created: '2026-07-17'
description: Yubi (formerly CredAvenue) is an Indian debt and credit technology company operating a full-stack digital marketplace that connects enterprises, lenders, and investors across India's credit ecosystem. Its product suite spans Yubi Loans for corporate borrowing, Yubi Co.Lend for bank/NBFC co-lending partnerships with one-time API integration, Yubi Pools for securitisation and ABS deal-making, Yubi Invest for fixed-income and debt investing, and Yubi Flow for supply-chain financing. Founded in 2020 and headquartered in Chennai, the company reached unicorn status in 2022 and exposes self-serve APIs for co-lending and loan-origination data exchange through its developer portal at developer.go-yubi.com. This profile was seeded from the Lightspeed Venture Partners portfolio and enriched from Yubi's public web surface.
image: https://www.go-yubi.com/favicon.svg
layout: provider
modified: '2026-07-21'
name: Yubi
nav: Providers
network: true
overview: 'Yubi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Credit, and Debt Markets.


  Yubi''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yubi/yubi-2026-10-11T194939.png
security:
- kind: domain-security
  name: Yubi Domain Security
  slug: yubi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Yubi Trust Center
  slug: yubi-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR, FIPS 140
slug: yubi
tags:
- Company
- Fintech
- Lending
- Credit
- Debt Markets
- Co-Lending
- Securitisation
- Supply Chain Finance
- Financial Services
- India
website: https://www.go-yubi.com/
---
