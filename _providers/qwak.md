---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/qwak/plans/qwak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qwak-plans-pricing.yml
- group: other
  title: JFrog
  type: ParentCompany
  url: https://apis.io/providers/jfrog/
- group: auth
  href: https://artifacts.apis.io/qwak/security/qwak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qwak.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qwak.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qwak.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qwak-ai
- group: company
  title: ''
  type: Blog
  url: https://www.qwak.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qwak.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.qwak.ai
- group: start
  title: ''
  type: Login
  url: https://app.qwak.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qwak.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/qwak/packages/qwak-packages.yml
  title: ''
  type: Packages
  url: packages/qwak-packages.yml
- group: build
  href: https://artifacts.apis.io/qwak/packages/qwak-packages.yml
  title: ''
  type: SDKs
  url: packages/qwak-packages.yml
- group: build
  href: https://artifacts.apis.io/qwak/cli/qwak-cli.yml
  title: ''
  type: CLI
  url: cli/qwak-cli.yml
- group: auth
  href: https://artifacts.apis.io/qwak/authentication/qwak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwak-authentication.yml
created: '2026-07-17'
description: Qwak is an end-to-end production machine learning platform that lets data science and ML engineering teams build, train, deploy, monitor, and manage models with minimal engineering friction. The platform unifies MLOps, LLMOps, and a Feature Store, covering model registry and management, GPU/CPU training, production deployment as real-time API endpoints, batch inference or streaming, real-time monitoring and anomaly detection, LLM prompt management, and vector storage. Developers interact with the platform through the `qwak` CLI, the Python SDKs (qwak-sdk, qwak-core, qwak-inference), and a public Go SDK. Qwak was acquired by JFrog and rebranded JFrog ML; its documentation now lives on docs.jfrog.com and the successor SDK is `frogml`. Surfaced in the API Evangelist network as a portfolio company of Bessemer Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qwak.png
layout: provider
modified: '2026-07-20'
name: Qwak
nav: Providers
network: true
overview: 'Qwak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, MLOps, and LLMOps.


  Qwak''s developer surface includes documentation, engineering blog, pricing, signup flow, CLI, authentication, and 10 more developer resources.'
plans:
- name: Qwak Plans Pricing
  plan_count: 7
  slug: qwak-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qwak/qwak-2026-09-02T152731.png
security:
- kind: authentication
  name: Qwak Authentication
  slug: qwak-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qwak Domain Security
  slug: qwak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qwak
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MLOps
- LLMOps
- Feature Store
- Model Deployment
- Model Monitoring
- Developer Tools
website: https://www.qwak.com/
---
