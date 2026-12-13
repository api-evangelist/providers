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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: The files API from Bunch — 2 operation(s) for files.
  name: Bunch Files API
  slug: joinbunch-com-files-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bunch/hosts/bunch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunch-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunch/vendors/bunch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunch-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bunch.capital/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bunch.capital/blog-posts/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.bunch.capital/
- group: company
  title: ''
  type: Blog
  url: https://www.bunch.capital/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bunch.capital/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bunch.capital/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.bunch.capital/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bunchcapital
- group: company
  title: ''
  type: About
  url: https://www.bunch.capital/company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bunchcapital/
- group: auth
  href: https://artifacts.apis.io/bunch/security/bunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunch-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.bunch.capital/library-category/guides
- group: commercial
  href: https://artifacts.apis.io/bunch/terms/bunch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bunch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bunch/privacy/bunch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bunch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bunch/eligibility/bunch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bunch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bunch/ai-preferences/bunch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bunch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bunch/data-license/bunch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bunch-data-license.yml
created: '2026-07-17'
description: Bunch is a Berlin-based financial technology company building AI-native infrastructure for private markets. Its all-in-one platform combines secure data infrastructure, AI-powered workflows, and expert fund services so venture capital and private equity funds and investors can seamlessly transact, close, and securely operate — spanning fund administration, SPV and vehicle setup, investor onboarding and KYC, capital calls, and reporting. Bunch was surfaced as a portfolio company of 500 Global and Northzone and profiled into the API Evangelist network. Bunch operates a private, customer-facing product at app.bunch.capital and does not publish a public API, developer portal, or SDKs at this time.
image: https://cdn.prod.website-files.com/66768f27014cdc6878a27095/68f1ef65b00c7d1da8e88167_bunch.capital.webp
layout: provider
modified: '2026-10-06'
name: Bunch
nav: Providers
network: true
overview: 'Bunch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Private Markets, Fund Administration, and Fund Operations.


  Bunch''s developer surface includes pricing, engineering blog, documentation, and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -9.1
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 27.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bunch/bunch-2026-07-25T204103.png
security:
- kind: domain-security
  name: Bunch Domain Security
  slug: bunch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunch
tags:
- Company
- Fintech
- Private Markets
- Fund Administration
- Fund Operations
- Venture Capital
- Private Equity
- SPV
- Artificial Intelligence
- Fund Management
website: https://www.bunch.capital/
---
