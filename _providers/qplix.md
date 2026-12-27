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
  url: https://www.qplix.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.qplix.com/product/ecosystem/partnerships-integrations
- group: operate
  title: ''
  type: Support
  url: https://www.qplix.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.qplix.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qplix.com/data-privacy
- group: auth
  href: https://artifacts.apis.io/qplix/security/qplix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qplix-domain-security.yml
- group: other
  href: https://artifacts.apis.io/qplix/privacy/qplix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qplix-privacy-policy.yml
created: '2026-07-17'
description: QPLIX GmbH is a Munich-based wealth management software company offering QPLIX-Q, an all-in-one SaaS platform for professional investors, family offices, asset managers, and banks to consolidate, manage, and report on multi-asset-class portfolios. The platform automates portfolio management, trading and rebalancing, accounting, tax, and client reporting, integrating direct data feeds from 150+ custodian banks (UBS, Julius Baer, Deutsche Bank, and others) and leading market-data providers (LSEG, Moody's, S&P Dow Jones Indices, ISS ESG). QPLIX runs a self-hosted, API-based infrastructure on ISO 27001-certified European data centers, holds an ISAE 3402 attestation, and is registered with Germany's BaFin as an account information service provider (AISP). The company does not publish a public developer API or portal; integrations are delivered as managed add-ons and there is no OpenAPI, SDK, or developer documentation surface.
image: https://cdn.prod.website-files.com/6682cd4f542e53c02b4ef5ee/668d153e851a7df10f75019e_Logo%20QPLIX%20Square%20White.svg
layout: provider
modified: '2026-07-20'
name: QPLIX
nav: Providers
network: true
overview: 'QPLIX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Wealth Management, Portfolio Management, and Asset Management.


  QPLIX''s developer surface includes support, signup flow, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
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
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qplix/qplix-2026-09-02T152538.png
security:
- kind: domain-security
  name: QPLIX Domain Security
  slug: qplix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qplix
tags:
- Company
- Financial Services
- Wealth Management
- Portfolio Management
- Asset Management
- Family Office
- WealthTech
- Software-as-a-Service
- Reporting
- Germany
website: https://www.qplix.com/
---
