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
  href: https://artifacts.apis.io/first-tech-federal/security/first-tech-federal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-tech-federal-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/first-tech-federal/llms/first-tech-federal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-tech-federal-llms.txt
- group: agent
  href: https://artifacts.apis.io/first-tech-federal/well-known/first-tech-federal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-tech-federal-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.firsttechfed.com/
- group: operate
  title: ''
  type: Support
  url: https://www.firsttechfed.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firsttechfed.com/help/consumer-privacy
- group: company
  title: ''
  type: Blog
  url: https://www.firsttechfed.com/learn/article-gallery
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firsttechfed.com/rates
- group: start
  title: ''
  type: Login
  url: https://banking.firsttechfed.com/Authentication
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-tech-federal-credit-union
- group: other
  href: https://artifacts.apis.io/first-tech-federal/privacy/first-tech-federal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-tech-federal-privacy-policy.yml
created: '2026-07-23'
description: First Tech Federal Credit Union is a federally chartered, member-owned, not-for-profit financial cooperative headquartered in San Jose, California, and one of the largest credit unions in the United States. It was founded to serve employees of the technology industry and their families, and its membership is drawn heavily from workers at major technology employers. As an NCUA-insured credit union, First Tech offers consumer and business deposit accounts, lending, mortgages, credit cards, and wealth services delivered primarily through its website and mobile apps. Like the vast majority of US credit unions, First Tech publishes no first-party public developer portal or documented open API; consumer-permissioned financial data sharing is handled through third-party data aggregators (such as Plaid, MX, Finicity, and Akoya) rather than a directly documented first-party API surface. US open finance is voluntary and fragmented — the Financial Data Exchange (FDX) standard and the CFPB
  Section 1033 Personal Financial Data Rights rule are still emerging — and no first-party FDX-conformant data-access API or published Section 1033 posture was found for First Tech during this review.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: First Tech Federal Credit Union
nav: Providers
network: true
overview: 'First Tech Federal Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Open Finance.


  First Tech Federal Credit Union''s developer surface includes support, engineering blog, pricing, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 20.4
      score: 4.2
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-tech-federal/first-tech-federal-2026-07-25T214611.png
security:
- kind: domain-security
  name: First Tech Federal Credit Union Domain Security
  slug: first-tech-federal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: first-tech-federal
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Open Finance
website: https://www.firsttechfed.com/
---
