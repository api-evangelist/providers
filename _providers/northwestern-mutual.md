---
access_model:
  confidence: high
  label: No Public API
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.northwesternmutual.com/
  - https://github.com/northwesternmutual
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
  href: https://artifacts.apis.io/northwestern-mutual/security/northwestern-mutual-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/northwestern-mutual-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.northwesternmutual.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/northwesternmutual
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/northwestern-mutual
- group: company
  title: ''
  type: Blog
  url: https://news.northwesternmutual.com/
- group: operate
  title: ''
  type: Support
  url: https://www.northwesternmutual.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northwesternmutual.com/legal-information/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northwesternmutual.com/privacy-notices/
- group: start
  title: ''
  type: Login
  url: https://login.northwesternmutual.com/login
- group: auth
  href: https://artifacts.apis.io/northwestern-mutual/security/northwestern-mutual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northwestern-mutual-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/northwestern-mutual/security/northwestern-mutual-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/northwestern-mutual-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/northwestern-mutual/well-known/northwestern-mutual-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/northwestern-mutual-security.txt
- group: agent
  href: https://artifacts.apis.io/northwestern-mutual/well-known/northwestern-mutual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northwestern-mutual-well-known.yml
- group: build
  href: https://artifacts.apis.io/northwestern-mutual/packages/northwestern-mutual-packages.yml
  title: ''
  type: Packages
  url: packages/northwestern-mutual-packages.yml
- group: agent
  href: https://artifacts.apis.io/northwestern-mutual/llms/northwestern-mutual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northwestern-mutual-llms.txt
- group: other
  href: https://artifacts.apis.io/northwestern-mutual/eligibility/northwestern-mutual-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/northwestern-mutual-eligibility.yml
coverage:
  checked: '2026-08-28'
  detail: 'Northwestern Mutual runs a large internal API estate — domain and experience APIs behind a governed gateway, harmonized with GraphQL, described only in third-party vendor case studies — but exposes none of it publicly: there is no developer.* or api.* DNS record at all, and every spec path on the corporate host (/openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt) returns the site''s 404 page.'
  evidence:
  - status: 404
    url: https://www.northwesternmutual.com/openapi.json
  - status: 404
    url: https://www.northwesternmutual.com/api-docs
  - status: 404
    url: https://www.northwesternmutual.com/graphql
  - status: 404
    url: https://www.northwesternmutual.com/llms.txt
  - status: 0
    url: https://developer.northwesternmutual.com
  - status: 0
    url: https://api.northwesternmutual.com
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: Northwestern Mutual is a Milwaukee-based Fortune 500 mutual insurance and financial services company founded in 1857, providing life insurance, disability income insurance, long-term care insurance, annuities, investment products, brokerage and wealth management services to individuals, families and businesses through a nationwide network of financial advisors. The company operates a large internal API estate — domain and experience APIs behind an API gateway, with GraphQL used to harmonize them — but publishes no public developer program, API documentation or machine-readable contract; its public engineering presence is an open source GitHub organization and a Bugcrowd-managed responsible disclosure program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northwestern-mutual.png
layout: provider
modified: '2026-08-28'
name: Northwestern Mutual
nav: Providers
network: true
overview: 'Northwestern Mutual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Financial Services, Wealth Management, and Annuities.


  Northwestern Mutual''s developer surface includes engineering blog, support, and 14 more developer resources.'
press:
- date: ''
  title: Stocks Rise as AI Overshadows Inflation, Softening ...
  url: https://www.northwesternmutual.com/life-and-money/stocks-rise-as-ai-overshadows-inflation-softening-employment/
- date: ''
  title: Northwestern Mutual's CIO Jeff Sippel on productivity gains ...
  url: https://www.cio.com/video/2138806/northwestern-mutuals-cio-jeff-sippel-on-productivity-gains-with-ai.html
- date: ''
  title: Artificial Intelligence at Northwestern Mutual
  url: https://emerj.com/artificial-intelligence-at-northwestern-mutual/
- date: ''
  title: Northwestern Mutual News and Press Releases
  url: https://www.prnewswire.com/news/northwestern-mutual/
- date: ''
  title: Americans Trust Advisors More Than AI for Financial ...
  url: https://news.northwesternmutual.com/2025-08-05-Human-Connection-Over-Machines-Americans-Trust-Advisors-More-Than-AI-for-Financial-Advice,-Finds-Northwestern-Mutuals-2025-Planning-Progress-Study
random_paper: 0
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 16.6
      score: 20.7
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northwestern-mutual/northwestern-mutual-2026-10-11T111631.png
security:
- kind: domain-security
  name: Northwestern Mutual Domain Security
  slug: northwestern-mutual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Northwestern Mutual Vulnerability Disclosure
  slug: northwestern-mutual-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: northwestern-mutual
tags:
- Insurance
- Life Insurance
- Financial Services
- Wealth Management
- Annuities
- Investment Management
- Fortune 500
website: https://www.northwesternmutual.com
---
