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
  href: https://artifacts.apis.io/qognitive/security/qognitive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qognitive-domain-security.yml
- group: build
  href: https://artifacts.apis.io/qognitive/packages/qognitive-packages.yml
  title: ''
  type: Packages
  url: packages/qognitive-packages.yml
- group: build
  href: https://artifacts.apis.io/qognitive/packages/qognitive-packages.yml
  title: ''
  type: SDKs
  url: packages/qognitive-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.qognitive.io/technology/
- group: docs
  title: ''
  type: Documentation
  url: https://qognitive-qcog-core.readthedocs-hosted.com/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://qognitive-qcog-core.readthedocs-hosted.com/en/latest/api/qcml_sklearn_api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://qognitive-qcog-core.readthedocs-hosted.com/en/latest/
- group: company
  title: ''
  type: Blog
  url: https://www.qognitive.io/blog/
- group: company
  title: ''
  type: Website
  url: https://www.qognitive.io/
created: '2026-07-17'
description: Qognitive, Inc. is an AI company that develops QCML (Quantum Cognition Machine Learning), an analytical AI architecture positioned as an alternative to classical statistical modeling. Its product, Hone, targets high-dimensional, multi-modal, and noisy structured data — claiming near-linear scaling with feature count and accuracy improvements over industry-standard models, with peer-reviewed backing in Nature Scientific Reports and Risk.net. Hone is distributed as first-party Python packages (hone-io community edition and hone-io-enterprise) exposing scikit-learn-compatible regression and classification wrappers. The company was surfaced as a Ribbit Capital portfolio company. There is no public REST/HTTP API surface; integration is via the Python SDK.
image: https://www.qognitive.io/
layout: provider
modified: '2026-07-20'
name: Qognitive
nav: Providers
network: true
overview: 'Qognitive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Quantum, and Data Science.


  Qognitive''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 5 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 14.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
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
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qognitive/qognitive-2026-09-02T152621.png
security:
- kind: domain-security
  name: Qognitive Domain Security
  slug: qognitive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qognitive
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Quantum
- Data Science
- Python SDK
- Analytics
- Financial Services
website: https://www.qognitive.io/
---
