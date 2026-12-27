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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Infogram projects programmatically — list and copy projects, read and update project entities, upload image assets, publish and unpublish, delete, and export projects as image/PD
  name: Infogram API
  slug: infogram-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://infogram.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://infogram.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.infogram.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.infogram.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.infogram.com/
- group: operate
  title: ''
  type: Support
  url: https://support.infogram.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://infogram.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://infogram.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://infogram.com/signup
- group: start
  title: ''
  type: Login
  url: https://infogram.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infogram.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infogram.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infogram
- group: operate
  title: ''
  type: StatusPage
  url: https://infogram.statuspage.io/
- group: build
  href: https://artifacts.apis.io/infogram/packages/infogram-packages.yml
  title: ''
  type: Packages
  url: packages/infogram-packages.yml
- group: build
  href: https://artifacts.apis.io/infogram/packages/infogram-packages.yml
  title: ''
  type: SDKs
  url: packages/infogram-packages.yml
- group: auth
  href: https://artifacts.apis.io/infogram/authentication/infogram-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infogram-authentication.yml
- group: design
  href: https://artifacts.apis.io/infogram/conventions/infogram-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infogram-conventions.yml
- group: design
  href: https://artifacts.apis.io/infogram/conventions/infogram-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/infogram-conventions.yml
- group: design
  href: https://artifacts.apis.io/infogram/errors/infogram-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infogram-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infogram/lifecycle/infogram-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infogram-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/infogram/mcp/infogram-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infogram-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infogram/llms/infogram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infogram-llms.txt
- group: agent
  href: https://artifacts.apis.io/infogram/well-known/infogram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infogram-well-known.yml
- group: auth
  href: https://artifacts.apis.io/infogram/security/infogram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infogram-domain-security.yml
- group: design
  href: https://artifacts.apis.io/infogram/data-model/infogram-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infogram-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/infogram/terms/infogram-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infogram-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infogram/privacy/infogram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infogram-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infogram/eligibility/infogram-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infogram-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infogram/data-license/infogram-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infogram-data-license.yml
created: '2026-07-17'
description: Infogram is a data visualization platform (based in Riga, Latvia, part of the Prezi family) that lets writers, marketers, journalists, researchers, and analysts turn raw data into interactive infographics, charts, maps, reports, and dashboards that can be embedded or shared anywhere. Its REST API at api.infogram.com uses bearer-token authentication and lets developers list and copy projects, read and update project entities (text, charts, images), upload image assets, publish and unpublish projects, delete projects, and export a project as PNG/JPG/PDF or zipped HTML. Long-running export/download tasks are monitored over Server-Sent Events via a task-status stream. First-party client libraries are published for PHP, Java, Node.js, and Ruby.
image: https://cdn.jifo.co/js/dist/f248da3747f83ee2a1a6a8768140ce82.png
layout: provider
modified: '2026-10-06'
name: Infogram
nav: Providers
network: true
overview: 'Infogram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Visualization, Infographics, Charts, and Dashboards.


  Infogram''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - latvia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 30.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infogram/infogram-2026-07-25T222416.png
security:
- kind: authentication
  name: Infogram Authentication
  slug: infogram-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Infogram Domain Security
  slug: infogram-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: infogram
tags:
- Company
- Data Visualization
- Infographics
- Charts
- Dashboards
- Reporting
- Business Intelligence
- Content
- Embed
website: https://infogram.com
---
