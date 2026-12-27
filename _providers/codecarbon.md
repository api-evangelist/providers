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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: CodeCarbon Agentic Access
  operation_count: 37
  slug: codecarbon-agentic-access
  summary_line: 37 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Auth API from CodeCarbon — 4 operation(s) for auth.
  name: CodeCarbon Auth API
  slug: codecarbon-auth-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The CodeCarbon API API from CodeCarbon — 1 operation(s) for codecarbon api.
  name: CodeCarbon CodeCarbon API
  slug: codecarbon-codecarbon-api-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Emissions API from CodeCarbon — 3 operation(s) for emissions.
  name: CodeCarbon Emissions API
  slug: codecarbon-emissions-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Experiments API from CodeCarbon — 4 operation(s) for experiments.
  name: CodeCarbon Experiments API
  slug: codecarbon-experiments-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The FastAPI API from CodeCarbon — 1 operation(s) for fastapi.
  name: CodeCarbon Fast API
  slug: codecarbon-fastapi-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Organizations API from CodeCarbon — 6 operation(s) for organizations.
  name: CodeCarbon Organizations API
  slug: codecarbon-organizations-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Project tokens API from CodeCarbon — 2 operation(s) for project tokens.
  name: CodeCarbon Project tokens API
  slug: codecarbon-project-tokens-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Projects API from CodeCarbon — 4 operation(s) for projects.
  name: CodeCarbon Projects API
  slug: codecarbon-projects-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Runs API from CodeCarbon — 5 operation(s) for runs.
  name: CodeCarbon Runs API
  slug: codecarbon-runs-api
- baseURL: https://api.codecarbon.io/api
  baseurl_source: declared
  description: The Telemetry API from CodeCarbon — 1 operation(s) for telemetry.
  name: CodeCarbon Telemetry API
  slug: codecarbon-telemetry-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/codecarbon/capabilities/codecarbon-capability-edges.yml
  title: CodeCarbon Business Capability Map
  type: CapabilityMap
  url: capabilities/codecarbon-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/conventions/codecarbon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codecarbon-conventions.yml
- group: agent
  href: https://artifacts.apis.io/codecarbon/agentic-access/codecarbon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codecarbon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/rules/codecarbon-rules.yml
  title: ''
  type: Spectral
  url: rules/codecarbon-rules.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/json-ld/codecarbon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codecarbon-context.jsonld
- group: design
  href: https://artifacts.apis.io/codecarbon/vocabulary/codecarbon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codecarbon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/data-model/codecarbon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codecarbon-data-model.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/errors/codecarbon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codecarbon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codecarbon/conformance/codecarbon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codecarbon-conformance.yml
- group: other
  href: https://artifacts.apis.io/codecarbon/hosts/codecarbon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codecarbon-hosts.yml
- group: other
  href: https://artifacts.apis.io/codecarbon/vendors/codecarbon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codecarbon-vendors.yml
- group: build
  href: https://artifacts.apis.io/codecarbon/packages/codecarbon-packages.yml
  title: ''
  type: SDKs
  url: packages/codecarbon-packages.yml
- group: build
  href: https://artifacts.apis.io/codecarbon/packages/codecarbon-packages.yml
  title: ''
  type: Packages
  url: packages/codecarbon-packages.yml
- group: auth
  href: https://artifacts.apis.io/codecarbon/authentication/codecarbon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codecarbon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codecarbon/security/codecarbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecarbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codecarbon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codecarbon.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codecarbon.io/latest/reference/api/
- group: company
  title: ''
  type: Blog
  url: https://codecarbon.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mlco2
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.codecarbon.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codecarbon.io/latest/tutorials/first-tracking/
created: '2026-11-24'
description: CodeCarbon is an open-source project (mlco2 on GitHub) that estimates the carbon emissions of computing. Its Python package and CLI track energy use of CPU, GPU and RAM during code execution, and optionally upload runs to the CodeCarbon dashboard through a FastAPI-based REST API at api.codecarbon.io covering organizations, projects, experiments, runs and emissions.
image: https://codecarbon.io/_astro/codecarbon-logo.aJ0_cFwM.svg
json_schemas:
- name: EmissionCreate
  property_count: 16
  slug: codecarbon-emission-create
- name: Emission
  property_count: 17
  slug: codecarbon-emission
- name: ExperimentReport
  property_count: 25
  slug: codecarbon-experiment-report
- name: RunReport
  property_count: 30
  slug: codecarbon-run-report
- name: Run
  property_count: 16
  slug: codecarbon-run
- name: TelemetryCreate
  property_count: 74
  slug: codecarbon-telemetry-create
jsonld:
- class_count: 26
  name: Codecarbon Context
  property_count: 121
  slug: codecarbon-context
layout: provider
modified: '2026-11-24'
name: CodeCarbon
nav: Providers
network: true
overview: 'CodeCarbon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, CodeCarbon API, Emissions API, and 7 more. Tagged areas include Company, Carbon Emissions, Sustainability, Machine Learning, and Open Source.


  The CodeCarbon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CodeCarbon''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CodeCarbon API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 6
  slug: codecarbon-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 90.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CodeCarbon Authentication
  slug: codecarbon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CodeCarbon Domain Security
  slug: codecarbon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codecarbon
tags:
- Company
- Carbon Emissions
- Sustainability
- Machine Learning
- Open Source
- Python
- Green Software
website: https://codecarbon.io/
---
