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
  href: https://artifacts.apis.io/crosslend/security/crosslend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crosslend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crosslend.com
- group: company
  title: ''
  type: Blog
  url: https://crosslend.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://crosslend.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crosslend.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crosslend.com/terms-of-use/#privacy-policy
- group: start
  title: ''
  type: Login
  url: https://marketplace.crosslend.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/9363391
created: '2026-07-17'
description: CrossLend is a Berlin-based fintech providing digital debt technology for the private lending and securitisation space. Its platform offers Portfolio Analytics for loan-level data validation, granular portfolio insights and automated reporting, and Securitisation-as-a-Service that digitises and automates the issuance of financial instruments, including SPV setup, legal and compliance frameworks and audit-proof reporting. CrossLend serves banks, asset managers and institutional lenders across Europe, and is backed by Earlybird and Northzone. The company exposes no public developer API surface today; this profile tracks its identity and security posture in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crosslend.png
layout: provider
modified: '2026-07-18'
name: Crosslend
nav: Providers
network: true
overview: 'Crosslend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Securitisation, and Portfolio Analytics.


  Crosslend''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 20.4
      score: 6.4
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crosslend/crosslend-2026-07-25T210801.png
security:
- kind: domain-security
  name: Crosslend Domain Security
  slug: crosslend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crosslend
tags:
- Company
- Fintech
- Lending
- Securitisation
- Portfolio Analytics
- Debt Capital Markets
- Banking
- Europe
website: https://www.crosslend.com
---
