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
  - '{''url'': ''https://edools.com'', ''status'': 301, ''note'': ''declared website redirects to https://herospark.com/ — a different registrable domain (edools.com -> herospark.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated REST API for managing an Edools school — team and role administration, content (courses, learning paths, lessons, media), student management and engagement triggers, and school pro
  name: Edools Core API
  slug: edools-core-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://edools.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plataforma.edools.com/desenvolvedores
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edools.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.edools.com/file.05_api.html
- group: operate
  title: ''
  type: Support
  url: https://ajuda.herospark.com/
- group: company
  title: ''
  type: Blog
  url: https://herospark.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://herospark.com/calculadora-de-taxas
- group: start
  title: ''
  type: SignUp
  url: https://app.herospark.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.herospark.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://herospark.com/termos-de-uso-herospark/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herospark.com/politicas-de-privacidade/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Edools
- group: operate
  title: ''
  type: StatusPage
  url: https://status.herospark.com/
- group: auth
  href: https://artifacts.apis.io/edools/authentication/edools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edools-authentication.yml
- group: design
  href: https://artifacts.apis.io/edools/conventions/edools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edools-conventions.yml
- group: design
  href: https://artifacts.apis.io/edools/errors/edools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edools/lifecycle/edools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edools-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/edools/packages/edools-packages.yml
  title: ''
  type: Packages
  url: packages/edools-packages.yml
- group: build
  href: https://artifacts.apis.io/edools/packages/edools-packages.yml
  title: ''
  type: SDKs
  url: packages/edools-packages.yml
- group: build
  href: https://artifacts.apis.io/edools/cli/edools-cli.yml
  title: ''
  type: CLI
  url: cli/edools-cli.yml
- group: auth
  href: https://artifacts.apis.io/edools/security/edools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edools-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/edools/llms/edools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edools-llms.txt
- group: other
  href: https://artifacts.apis.io/edools/privacy/edools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edools-privacy-policy.yml
created: '2026-07-17'
description: Edools is a Brazilian e-learning and digital-education platform for creating, hosting, and selling online courses, learning paths, and training programs under a white-label school (LMS) with a Netflix-style members area, video hosting, and student engagement tools. The platform is now delivered as HeroSpark (edools.com redirects to herospark.com), a digital-product sales suite for course creators covering checkout, payments (SparkPay), members areas, and a student mobile app. Edools exposes a token-authenticated REST API (base host per-school on myedools.com) for team, content, and student management, plus first-party Ruby and PHP client libraries and theme development tooling, letting integrators sync courses, students, enrollments, and school products with external systems.
image: https://herospark.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Edools
nav: Providers
network: true
overview: 'Edools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, LMS, and Online Courses.


  Edools'' developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 16 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 28.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 28.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edools/edools-2026-07-25T212856.png
security:
- kind: authentication
  name: Edools Authentication
  slug: edools-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Edools Domain Security
  slug: edools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edools
tags:
- Company
- Education
- E-Learning
- LMS
- Online Courses
- EdTech
- Content Management
- Digital Products
- Brazil
- REST
website: https://edools.com
---
