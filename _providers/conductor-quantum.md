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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Control API for managing labs, experiments, jobs, and quantum resources. Requires an API token (Bearer) for authentication.
  name: Conductor Quantum Control API
  slug: conductor-quantum-control-api
- baseURL: https://api.conductorquantum.com
  baseurl_source: declared
  description: Conductor Quantum API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Conductor Quantum API
  slug: conductor-quantum-api
artifact_total: 13
asyncapis:
- description: ''
  name: Conductor Quantum Webhooks
  slug: conductor-quantum-webhooks
common:
- group: design
  href: https://artifacts.apis.io/conductor-quantum/rules/conductor-quantum-rules.yml
  title: ''
  type: Spectral
  url: rules/conductor-quantum-rules.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/json-ld/conductor-quantum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conductor-quantum-context.jsonld
- group: design
  href: https://artifacts.apis.io/conductor-quantum/vocabulary/conductor-quantum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conductor-quantum-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/asyncapi/conductor-quantum-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/conductor-quantum-webhooks.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/data-model/conductor-quantum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conductor-quantum-data-model.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/conventions/conductor-quantum-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/conductor-quantum-conventions.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/conventions/conductor-quantum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conductor-quantum-conventions.yml
- group: start
  href: https://artifacts.apis.io/conductor-quantum/sandbox/conductor-quantum-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conductor-quantum-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/conductor-quantum/authentication/conductor-quantum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conductor-quantum-authentication.yml
- group: design
  href: https://artifacts.apis.io/conductor-quantum/conformance/conductor-quantum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conductor-quantum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conductor-quantum/llms/conductor-quantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conductor-quantum-llms.txt
- group: auth
  href: https://artifacts.apis.io/conductor-quantum/well-known/conductor-quantum-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conductor-quantum-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/conductor-quantum/well-known/conductor-quantum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conductor-quantum-well-known.yml
- group: other
  href: https://artifacts.apis.io/conductor-quantum/hosts/conductor-quantum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conductor-quantum-hosts.yml
- group: other
  href: https://artifacts.apis.io/conductor-quantum/vendors/conductor-quantum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conductor-quantum-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conductorquantum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conductorquantum.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.conductorquantum.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conductorquantum
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.conductorquantum.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.conductorquantum.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.conductorquantum.com/api-reference/control/labs/list
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conductorquantum.com/control/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conductorquantum.com/
- group: auth
  href: https://artifacts.apis.io/conductor-quantum/security/conductor-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conductor-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conductorquantum.com
coverage:
  checked: '2026-12-14'
  detail: Documentation provides example API calls but no machine‑readable OpenAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://docs.conductorquantum.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Conductor Quantum develops a quantum superintelligence platform that enables researchers and engineers to design, simulate, and control quantum hardware across a range of qubit technologies, including superconducting, spin, and topological qubits. The company provides software tools for quantum computing, machine learning, and automation, aiming to accelerate the development of scalable quantum computers.
image: https://conductorquantum.com/conductor-editorial-social-v1.png
json_schemas:
- name: GetApiV1JobsJobidResponse
  property_count: 17
  slug: conductor-quantum-get-api-v1-jobs-jobid-response
- name: GetV0ModelsModelResponse
  property_count: 7
  slug: conductor-quantum-get-v0-models-model-response
- name: PostApiV1LabsLabidJobsRequest
  property_count: 6
  slug: conductor-quantum-post-api-v1-labs-labid-jobs-request
- name: PostV0CodaAgentsRequest
  property_count: 7
  slug: conductor-quantum-post-v0-coda-agents-request
- name: PostV0CodaQpusRequest
  property_count: 7
  slug: conductor-quantum-post-v0-coda-qpus-request
- name: PostV0CodaToolsSimulateResponse
  property_count: 10
  slug: conductor-quantum-post-v0-coda-tools-simulate-response
jsonld:
- class_count: 41
  name: Conductor Quantum Context
  property_count: 84
  slug: conductor-quantum-context
layout: provider
modified: '2026-12-14'
name: Conductor Quantum
nav: Providers
network: true
overview: 'Conductor Quantum is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Superintelligence, Software Platform, and Research Tools.


  The Conductor Quantum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Conductor Quantum''s developer surface includes sandbox, authentication, changelog, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Conductor Quantum API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 4
  slug: conductor-quantum-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 38.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 48.8
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 40.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Conductor Quantum Authentication
  slug: conductor-quantum-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Conductor Quantum Domain Security
  slug: conductor-quantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conductor-quantum
tags:
- Company
- Quantum Computing
- Superintelligence
- Software Platform
- Research Tools
website: https://www.conductorquantum.com
---
