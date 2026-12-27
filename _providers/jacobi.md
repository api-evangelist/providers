---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/jacobi/security/jacobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jacobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jacobistrategies.com/
- group: start
  title: ''
  type: Login
  url: https://app.jacobistrategies.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jacobistrategies.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jacobistrategies.com/insights/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.jacobistrategies.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jacobistrategies.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.jacobistrategies.com/about-us/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.jacobistrategies.com/case-studies/
- group: company
  title: ''
  type: Careers
  url: https://www.jacobistrategies.com/careers/
- group: commercial
  title: ''
  type: Licenses
  url: https://www.jacobistrategies.com/licenses/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jacobi-strategies/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCfFfOlByafFSY_duoArTH6Q
- group: agent
  href: https://artifacts.apis.io/jacobi/llms/jacobi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jacobi-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/jacobi-stock
- group: other
  href: https://artifacts.apis.io/jacobi/privacy/jacobi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jacobi-privacy-policy.yml
created: '2026-08-04'
description: Jacobi (Jacobi, Inc.) builds a cloud-native, API-first technology platform for multi-asset portfolio design, analytics and client engagement, used by asset managers, wealth managers and RIAs, asset owners and pension funds, and investment consultants and OCIOs. The platform spans portfolio construction and asset-allocation modeling, risk analysis, a Model Portfolio Management Solution (MPMS) covering the model portfolio lifecycle, custom portfolio solutions, an OCIO solution, and the Jacobi Data Engine, which unifies fragmented investment datasets and automates integration, construction, risk and reporting workflows. Jacobi markets an open-architecture API layer and a Python-based Software Development Kit that let analysts and developers build custom models, automate data processes and connect proprietary systems, market data providers, custodians and risk engines. Each client runs on its own private deployment with data segregation, encryption in transit and at rest, fine-grained
  permissions, enterprise IAM integration, audit logging and continuous monitoring — so the API and SDK surface is provisioned per tenant and is not publicly documented or self-serve. Founded by investment professionals and technologists, headquartered in San Francisco with offices in London and Brisbane; raised a Series A led by QIC in 2022.
image: https://www.jacobistrategies.com/wp-content/uploads/2023/06/Logo.jpg
layout: provider
modified: '2026-08-04'
name: Jacobi
nav: Providers
network: true
overview: 'Jacobi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment Management, Portfolio Analytics, Asset Allocation, and Multi-Asset.


  Jacobi''s developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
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
screenshot: https://apis.io/screenshots/jacobi/jacobi-2026-08-07T170939.png
security:
- kind: domain-security
  name: Jacobi Domain Security
  slug: jacobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jacobi
tags:
- Company
- Investment Management
- Portfolio Analytics
- Asset Allocation
- Multi-Asset
- Wealth Management
- Fintech
- Risk Analytics
- Model Portfolios
- ocio
- Financial Services
- Software-as-a-Service
website: https://www.jacobistrategies.com/
---
