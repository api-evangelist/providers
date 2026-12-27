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
  href: https://artifacts.apis.io/sigopt/security/sigopt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigopt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigopt.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigopt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sigopt
- group: build
  href: https://artifacts.apis.io/sigopt/packages/sigopt-packages.yml
  title: ''
  type: Packages
  url: packages/sigopt-packages.yml
- group: build
  href: https://artifacts.apis.io/sigopt/packages/sigopt-packages.yml
  title: ''
  type: SDKs
  url: packages/sigopt-packages.yml
created: '2026-07-17'
description: SigOpt was a machine learning experimentation and optimization platform whose API applied ensemble Bayesian and black-box optimization to tune model hyperparameters, run design-of-experiments, and track experiment metadata at scale. Developers integrated its REST API and first-party clients (Python, Java, R, scikit-learn, Spark, MATLAB) to drive automated hyperparameter search from their training loops. SigOpt was acquired by Intel in 2020 and its hosted API and platform were subsequently discontinued; sigopt.com now redirects to an Intel corporate redirector and the api./app./docs.sigopt.com hosts no longer resolve. The GitHub organization (github.com/sigopt) and the published client libraries remain public as historical, first-party artifacts, including an open-sourced server and optimization engine (sigopt-server, sigoptlite, libsigopt).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sigopt.png
layout: provider
modified: '2026-07-21'
name: SigOpt
nav: Providers
network: true
overview: SigOpt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Machine Learning, Optimization, Hyperparameter Tuning, and Experimentation.
random_paper: 22
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigopt/sigopt-2026-09-02T155440.png
security:
- kind: domain-security
  name: SigOpt Domain Security
  slug: sigopt-domain-security
  summary_line: TLSv1.3
slug: sigopt
tags:
- Company
- Machine Learning
- Optimization
- Hyperparameter Tuning
- Experimentation
- Bayesian Optimization
- MLOps
- Data Science
- Defunct
website: https://sigopt.com
---
