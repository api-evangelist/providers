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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dezerv.in/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.dezerv.in/
- group: company
  title: ''
  type: Blog
  url: https://www.dezerv.in/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.dezerv.in/faqs/
- group: start
  title: ''
  type: Login
  url: https://client.dezerv.in/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dezerv.in/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dezerv.in/terms/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.dezerv.in/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.dezerv.in/security/
- group: auth
  href: https://artifacts.apis.io/dezerv/security/dezerv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dezerv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dezerv/terms/dezerv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dezerv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dezerv/privacy/dezerv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dezerv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dezerv/compliance/dezerv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dezerv-compliance.yml
- group: other
  href: https://artifacts.apis.io/dezerv/eligibility/dezerv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dezerv-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dezerv/data-license/dezerv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dezerv-data-license.yml
created: '2026-07-17'
description: Dezerv (Dezerv Investments Private Limited) is an Indian wealth-management platform building a house of investment solutions for affluent Indians. It offers discretionary Portfolio Management Services (PMS), curated mutual-fund portfolios, bonds, an Investment Portfolio Analyser (IPA), a Wealth Monitor for tracking held-away assets, and ESOP financing, alongside a research-led investment philosophy and a weekly money newsletter. Dezerv is a SEBI-registered Portfolio Manager (INP000007377) and Investment Manager to a Category-I AIF / Angel Fund; mutual-fund distribution is via its AMFI-registered subsidiary. The company is client-facing (client.dezerv.in portal) and does not publish a public developer API surface. This API Evangelist profile enriches the company identity, links, and security posture rather than an API.
image: https://framerusercontent.com/assets/pYcX2DwUVTEKGhwCSJzs6DdrJI.png
layout: provider
modified: '2026-10-06'
name: Dezerv
nav: Providers
network: true
overview: 'Dezerv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Wealth Management, Investment, and Portfolio Management.


  Dezerv''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/dezerv/dezerv-2026-10-11T103715.png
security:
- kind: domain-security
  name: Dezerv Domain Security
  slug: dezerv-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Dezerv Trust Center
  slug: dezerv-trust-center
  summary_line: ISO 27001
slug: dezerv
tags:
- Company
- Services
- Wealth Management
- Investment
- Portfolio Management
- Mutual Funds
- Fintech
- India
- Financial Services
website: https://www.dezerv.in/
---
