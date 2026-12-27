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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Gentrace Agentic Access
  operation_count: 16
  slug: gentrace-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://gentrace.ai/api
  baseurl_source: declared
  description: The Datasets API from Gentrace — 2 operation(s) for datasets.
  name: Gentrace Datasets API
  slug: gentrace-datasets-api
- baseURL: https://gentrace.ai/api
  baseurl_source: declared
  description: The Experiments API from Gentrace — 2 operation(s) for experiments.
  name: Gentrace Experiments API
  slug: gentrace-experiments-api
- baseURL: https://gentrace.ai/api
  baseurl_source: declared
  description: The Pipelines API from Gentrace — 2 operation(s) for pipelines.
  name: Gentrace Pipelines API
  slug: gentrace-pipelines-api
- baseURL: https://gentrace.ai/api
  baseurl_source: declared
  description: The Test Cases API from Gentrace — 2 operation(s) for test cases.
  name: Gentrace Test Cases API
  slug: gentrace-test-cases-api
artifact_total: 15
collections:
- collection_type: open
  name: Gentrace Datasets API
  slug: open-gentrace-datasets-api
- collection_type: open
  name: Gentrace Datasets Experiments API
  slug: open-gentrace-experiments-api
- collection_type: open
  name: Gentrace Datasets Pipelines API
  slug: open-gentrace-pipelines-api
- collection_type: open
  name: Gentrace Datasets TestCases API
  slug: open-gentrace-testcases-api
common:
- group: other
  href: https://artifacts.apis.io/gentrace/capabilities/gentrace-capability-edges.yml
  title: Gentrace Business Capability Map
  type: CapabilityMap
  url: capabilities/gentrace-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/gentrace/security/gentrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gentrace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gentrace/agentic-access/gentrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gentrace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gentrace/authentication/gentrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gentrace-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gentrace.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gentrace.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gentrace.ai/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gentrace
- group: build
  href: https://artifacts.apis.io/gentrace/packages/gentrace-packages.yml
  title: ''
  type: Packages
  url: packages/gentrace-packages.yml
- group: build
  href: https://artifacts.apis.io/gentrace/packages/gentrace-packages.yml
  title: ''
  type: SDKs
  url: packages/gentrace-packages.yml
- group: design
  href: https://artifacts.apis.io/gentrace/errors/gentrace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gentrace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gentrace/conventions/gentrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gentrace-conventions.yml
- group: design
  href: https://artifacts.apis.io/gentrace/data-model/gentrace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gentrace-data-model.yml
- group: other
  href: https://artifacts.apis.io/gentrace/overlays/gentrace-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gentrace-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gentrace/conformance/gentrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gentrace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gentrace/mcp/gentrace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gentrace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gentrace/llms/gentrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gentrace-llms.txt
- group: design
  href: https://artifacts.apis.io/gentrace/lifecycle/gentrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gentrace-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gentrace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Gentrace was a developer platform for evaluating and testing LLM and AI applications ("evals as infrastructure"). It provided pipelines, datasets, experiments, and test cases so teams could run offline and online evaluations, grade model outputs, track regressions, and observe AI features in production via OpenTelemetry-based instrumentation. The platform shipped a REST API (v4) secured with bearer API keys, first-party Python and TypeScript/Node SDKs, and a documented object model of pipelines, datasets, experiments, and test cases. Gentrace was based in San Francisco and backed by Matrix Partners. The company has since shut down its hosted product, but its OpenAPI specification, SDK packages, and documentation mirror remain publicly available.
image: https://mintcdn.com/gentrace/9dIPysEl4JbHm2X9/logo/dark.svg
layout: provider
modified: '2026-07-19'
name: Gentrace
nav: Providers
network: true
overview: 'Gentrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Datasets API, Experiments API, Pipelines API, and 1 more. Tagged areas include Company, Artificial Intelligence, LLM, Evaluation, and Testing.


  The Gentrace catalog on APIs.io includes 1 Spectral governance ruleset.


  Gentrace''s developer surface includes authentication, documentation, API reference, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Gentrace API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: gentrace-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gentrace/gentrace-2026-07-25T215644.png
security:
- kind: authentication
  name: Gentrace Authentication
  slug: gentrace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gentrace Domain Security
  slug: gentrace-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Build an evaluation dataset with test cases
  slug: gentrace-build-eval-dataset
  url: https://artifacts.apis.io/gentrace/skills/gentrace-build-eval-dataset.md
- name: Run and track an evaluation experiment
  slug: gentrace-run-experiment
  url: https://artifacts.apis.io/gentrace/skills/gentrace-run-experiment.md
- name: Set up an evaluation pipeline
  slug: gentrace-set-up-pipeline
  url: https://artifacts.apis.io/gentrace/skills/gentrace-set-up-pipeline.md
slug: gentrace
tags:
- Company
- Artificial Intelligence
- LLM
- Evaluation
- Testing
- Observability
- Machine Learning
- Developer Tools
- Defunct
website: https://gentrace.ai
---
