---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated REST API for submitting Coiled batch jobs (single job scripts) to run on cloud VMs and Dask clusters.
  name: Coiled Batch REST API
  slug: coiled-batch-rest-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/coiled/plans/coiled-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coiled-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://coiled.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coiled.io/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coiled.io/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coiled.io/user_guide/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coiled.io/user_guide/setup/index.html
- group: company
  title: ''
  type: Blog
  url: https://docs.coiled.io/blog/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coiled.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.coiled.io/signup
- group: start
  title: ''
  type: Login
  url: https://cloud.coiled.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coiled.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coiled.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.coiled.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coiled
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coiled.io/user_guide/changelog.html
- group: operate
  href: https://artifacts.apis.io/coiled/changelog/coiled-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coiled-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coiled/authentication/coiled-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coiled-authentication.yml
- group: design
  href: https://artifacts.apis.io/coiled/conventions/coiled-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coiled-conventions.yml
- group: build
  href: https://artifacts.apis.io/coiled/packages/coiled-packages.yml
  title: ''
  type: Packages
  url: packages/coiled-packages.yml
- group: build
  href: https://artifacts.apis.io/coiled/packages/coiled-packages.yml
  title: ''
  type: SDKs
  url: packages/coiled-packages.yml
- group: build
  href: https://artifacts.apis.io/coiled/cli/coiled-cli.yml
  title: ''
  type: CLI
  url: cli/coiled-cli.yml
- group: agent
  href: https://artifacts.apis.io/coiled/llms/coiled-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coiled-llms.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.coiled.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.coiled.io/security
- group: auth
  href: https://artifacts.apis.io/coiled/security/coiled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coiled-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coiled/terms/coiled-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coiled-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coiled/privacy/coiled-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coiled-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coiled/compliance/coiled-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coiled-compliance.yml
- group: other
  href: https://artifacts.apis.io/coiled/eligibility/coiled-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coiled-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coiled/ai-preferences/coiled-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coiled-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coiled/data-license/coiled-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coiled-data-license.yml
created: '2026-07-17'
description: Coiled is a lightweight cloud compute platform that lets Python developers scale their code to thousands of cloud machines without managing Kubernetes, Docker, or infrastructure. Built by the maintainers of Dask, Coiled provisions cloud VMs and Dask clusters in a user's own AWS, GCP, or Azure account, automatically replicates the local software environment, runs the work across large clusters, and tears the resources back down when finished. It powers Dask clusters, serverless functions, batch jobs, hosted Jupyter notebooks, and interactive CLI jobs, and exposes a first-party Python client, a `coiled` command-line interface, and a token-authenticated REST API. Coiled was surfaced as a portfolio company of Bessemer Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Coiled Finops
  primary_unit: hour
  service_category: ''
  slug: coiled-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coiled.png
layout: provider
modified: '2026-07-18'
name: Coiled
nav: Providers
network: true
overview: 'Coiled is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cloud Computing, Data Science, and Dask.


  Coiled''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: Coiled Plans Pricing
  plan_count: 10
  slug: coiled-plans-pricing
- name: Coiled Price Estimates
  plan_count: 0
  slug: coiled-price-estimates
random_paper: 24
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 42.4
  provenance: null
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
screenshot: https://apis.io/screenshots/coiled/coiled-2026-07-25T210020.png
security:
- kind: authentication
  name: Coiled Authentication
  slug: coiled-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coiled Domain Security
  slug: coiled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coiled Trust Center
  slug: coiled-trust-center
  summary_line: SOC 2 Type II, ISO 27001
slug: coiled
tags:
- Company
- Artificial Intelligence
- Cloud Computing
- Data Science
- Dask
- Python
- Distributed Computing
- Machine Learning
- Serverless
website: https://coiled.io
---
