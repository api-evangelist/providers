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
  - '{''url'': ''https://www.tecton.ai'', ''status'': 301, ''note'': ''declared website redirects to https://www.databricks.com/ — a different registrable domain (tecton.ai -> databricks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: Low-latency online feature serving for model inference — read single or batched feature vectors, wildcard queries, and feature-service metadata. Authenticated with an Authorization Tecton-key header b
  name: Tecton FeatureService HTTP API
  slug: tecton-featureservice-http-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.tecton.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tecton.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tecton.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tecton.ai/docs/reading-feature-data/reading-online-features-for-inference-using-the-http-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tecton.ai/docs/tutorials/tecton-quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tecton-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://tecton.statuspage.io
- group: auth
  title: ''
  type: Compliance
  url: https://docs.tecton.ai/docs/security
- group: auth
  href: https://artifacts.apis.io/tecton/security/tecton-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tecton-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tecton/security/tecton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tecton-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tecton/authentication/tecton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tecton-authentication.yml
- group: build
  href: https://artifacts.apis.io/tecton/packages/tecton-packages.yml
  title: ''
  type: Packages
  url: packages/tecton-packages.yml
- group: build
  href: https://artifacts.apis.io/tecton/packages/tecton-packages.yml
  title: ''
  type: SDKs
  url: packages/tecton-packages.yml
- group: build
  href: https://artifacts.apis.io/tecton/cli/tecton-cli.yml
  title: ''
  type: CLI
  url: cli/tecton-cli.yml
- group: design
  href: https://artifacts.apis.io/tecton/conventions/tecton-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tecton-conventions.yml
- group: design
  href: https://artifacts.apis.io/tecton/conformance/tecton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tecton-conformance.yml
- group: design
  href: https://artifacts.apis.io/tecton/lifecycle/tecton-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tecton-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tecton/lifecycle/tecton-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tecton-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tecton/data-model/tecton-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tecton-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tecton/mcp/tecton-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tecton-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tecton/llms/tecton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tecton-llms.txt
- group: other
  href: https://artifacts.apis.io/tecton/compliance/tecton-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tecton-compliance.yml
created: '2026-07-17'
description: Tecton is the enterprise feature platform (feature store) for real-time machine learning and AI at scale. It transforms raw batch, streaming, and real-time data into ML-ready features and embeddings, orchestrates the pipelines that materialize them, and serves them to models online with low latency and ~100ms freshness while guaranteeing training/serving consistency. Developers define features as code with the Python SDK and `tecton` CLI, then read them for inference through the FeatureService HTTP API and open-source Python and Java client libraries. Backed by Andreessen Horowitz, Lux Capital, and SV Angel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tecton.png
layout: provider
modified: '2026-07-21'
name: Tecton
nav: Providers
network: true
overview: 'Tecton is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Machine Learning, Feature Store, Feature Platform, and MLOps.


  Tecton''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, and 17 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 26.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tecton/tecton-2026-09-02T162711.png
security:
- kind: authentication
  name: Tecton Authentication
  slug: tecton-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tecton Domain Security
  slug: tecton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tecton Trust Center
  slug: tecton-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tecton
tags:
- Company
- Machine Learning
- Feature Store
- Feature Platform
- MLOps
- Artificial Intelligence
- Real-Time Data
- SDK
website: https://www.tecton.ai
---
