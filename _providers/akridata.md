---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Programmatic access to Akridata Data Explorer via the first-party Python SDK (akride) and ingest CLI: data/dataset registration, catalog operations, explore and analyze jobs, image-based similarity se'
  name: Akridata Data Explorer API
  slug: akridata-data-explorer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/akridata/plans/akridata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akridata-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://akridata.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://akridata.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.akridata.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akridata.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akridata.ai/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://akridata.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://akridata.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://akridata.ai/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://app.akridata.ai/
- group: start
  title: ''
  type: Login
  url: https://app.akridata.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akridata.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akridata.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akridata-ai
- group: build
  href: https://artifacts.apis.io/akridata/packages/akridata-packages.yml
  title: ''
  type: Packages
  url: packages/akridata-packages.yml
- group: build
  href: https://artifacts.apis.io/akridata/packages/akridata-packages.yml
  title: ''
  type: SDKs
  url: packages/akridata-packages.yml
- group: build
  href: https://artifacts.apis.io/akridata/cli/akridata-cli.yml
  title: ''
  type: CLI
  url: cli/akridata-cli.yml
- group: auth
  href: https://artifacts.apis.io/akridata/authentication/akridata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akridata-authentication.yml
- group: agent
  href: https://artifacts.apis.io/akridata/llms/akridata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akridata-llms.txt
- group: auth
  href: https://artifacts.apis.io/akridata/security/akridata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akridata-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/akridata/terms/akridata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akridata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akridata/privacy/akridata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akridata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akridata/eligibility/akridata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akridata-eligibility.yml
created: '2026-07-17'
description: Akridata builds AI-powered visual data and inspection tooling for data-centric AI teams and manufacturers. Its Data Explorer product helps ML engineers visualize large image and video datasets, detect and remove outliers, check class balance, sample and de-duplicate data, run image-based similarity search, curate and label training sets, and analyze model accuracy. Data Explorer ships a first-party Python SDK (akride) plus Docker images and an ingest CLI for programmatic access to catalogs, explore/analyze jobs, similarity search, labeling, and visualization job metadata against the SaaS endpoint at app.akridata.ai. Akridata also offers Vision Assist, Vision Command, and Vision Copilot for real-time AI visual inspection and defect detection across manufacturing, automotive, medical device, railway, and agriculture. The company was acquired by Dimaag-AI and originally surfaced as a portfolio company of Accel and Partech.
image: https://akridata.ai/wp-content/uploads/2026/05/Akridata-Preview-Image-1.png
layout: provider
modified: '2026-10-06'
name: Akridata
nav: Providers
network: true
overview: 'Akridata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Data Curation, and Machine Learning.


  Akridata''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, signup flow, CLI, and 16 more developer resources.'
plans:
- name: Akridata Plans Pricing
  plan_count: 3
  slug: akridata-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akridata/akridata-2026-07-25T195516.png
security:
- kind: authentication
  name: Akridata Authentication
  slug: akridata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Akridata Domain Security
  slug: akridata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akridata
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Data Curation
- Machine Learning
- Visual Inspection
- Data Explorer
- MLOps
website: https://akridata.ai/
---
