---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API and Python SDK for tick-level synthetic market data — L1 quotes, L2 order book depth, trades, and individual order events at millisecond resolution, returned as Polars DataFrames. Free tier a
  name: Simudyne Pulse Synthetic Market Data API
  slug: simudyne-pulse-synthetic-market-data-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://simudyne.com/resources/feed/
- group: company
  title: ''
  type: Website
  url: https://simudyne.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pulse.simudyne.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pulse.simudyne.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pulse.simudyne.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://pulse.simudyne.com/auth/signin
- group: operate
  title: ''
  type: Support
  url: mailto:support@simudyne.com
- group: company
  title: ''
  type: Blog
  url: https://simudyne.com/resources/resource-type/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simudyne
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simudyne.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simudyne.com/privacy/
- group: build
  href: https://artifacts.apis.io/simudyne/packages/simudyne-packages.yml
  title: ''
  type: Packages
  url: packages/simudyne-packages.yml
- group: build
  href: https://artifacts.apis.io/simudyne/packages/simudyne-packages.yml
  title: ''
  type: SDKs
  url: packages/simudyne-packages.yml
- group: auth
  href: https://artifacts.apis.io/simudyne/authentication/simudyne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simudyne-authentication.yml
- group: design
  href: https://artifacts.apis.io/simudyne/conventions/simudyne-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simudyne-conventions.yml
- group: agent
  href: https://artifacts.apis.io/simudyne/llms/simudyne-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simudyne-llms.txt
- group: auth
  href: https://artifacts.apis.io/simudyne/security/simudyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simudyne-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/simudyne/terms/simudyne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simudyne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simudyne/privacy/simudyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simudyne-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simudyne/eligibility/simudyne-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simudyne-eligibility.yml
created: '2026-07-17'
description: Simudyne is a London-based enterprise simulation software company that builds AI-powered, agent-based (multi-agent) simulation technology for financial services and other industries. Its platform spans Simudyne Horizon (automated model discovery, calibration, and validation), Simudyne Pulse (multi-agent market simulation), and Simudyne Nexus (reasoning environments for training and optimization). Its developer-facing product, Pulse, is a synthetic market data platform exposing a REST API and a Python SDK that deliver tick-level L1/L2 synthetic order book data, order events, and trades at millisecond resolution for backtesting, algo development, market-impact studies, pre-trade TCA, and ML/reinforcement-learning training. Simudyne also maintains classic Java/Scala agent-based modeling SDK starter projects and runs on Google Cloud, AWS, Oracle, Red Hat, and NVIDIA infrastructure.
image: https://simudyne.com/
layout: provider
modified: '2026-10-06'
name: Simudyne
nav: Providers
network: true
overview: 'Simudyne is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Simulation, Agent-Based Modeling, Synthetic Data, and Market Data.


  Simudyne''s developer surface includes documentation, getting-started guide, signup flow, support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 20.6
      score: 5.9
      weight: 0.15
    base: 22.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simudyne/simudyne-2026-09-02T155603.png
security:
- kind: authentication
  name: Simudyne Authentication
  slug: simudyne-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Simudyne Domain Security
  slug: simudyne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simudyne
tags:
- Company
- Simulation
- Agent-Based Modeling
- Synthetic Data
- Market Data
- Financial Services
- Machine Learning
- Developer SDK
website: https://simudyne.com/
---
