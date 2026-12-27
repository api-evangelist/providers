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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cloud.nextmv.io
  baseurl_source: declared
  description: Nextmv API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Nextmv API
  slug: nextmv-api
artifact_total: 12
asyncapis:
- description: ''
  name: Nextmv Webhooks
  slug: nextmv-webhooks
common:
- group: design
  href: https://artifacts.apis.io/nextmv/rules/nextmv-rules.yml
  title: ''
  type: Spectral
  url: rules/nextmv-rules.yml
- group: design
  href: https://artifacts.apis.io/nextmv/json-ld/nextmv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextmv-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextmv/vocabulary/nextmv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextmv-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nextmv/asyncapi/nextmv-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nextmv-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nextmv/data-model/nextmv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextmv-data-model.yml
- group: build
  href: https://artifacts.apis.io/nextmv/cli/nextmv-cli.yml
  title: ''
  type: CLI
  url: cli/nextmv-cli.yml
- group: auth
  href: https://artifacts.apis.io/nextmv/authentication/nextmv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextmv-authentication.yml
- group: design
  href: https://artifacts.apis.io/nextmv/conformance/nextmv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextmv-conformance.yml
- group: other
  href: https://artifacts.apis.io/nextmv/hosts/nextmv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextmv-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextmv/vendors/nextmv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextmv-vendors.yml
- group: build
  href: https://artifacts.apis.io/nextmv/packages/nextmv-packages.yml
  title: ''
  type: SDKs
  url: packages/nextmv-packages.yml
- group: build
  href: https://artifacts.apis.io/nextmv/packages/nextmv-packages.yml
  title: ''
  type: Packages
  url: packages/nextmv-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nextmv.io/releases/
- group: auth
  href: https://artifacts.apis.io/nextmv/security/nextmv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextmv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextmv.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nextmv.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nextmv.io/cloud-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nextmv.io/learn/tutorials/
coverage:
  checked: '2026-12-17'
  detail: Docs are served as HTML shells without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://cloud.nextmv.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Nextmv provides a decision optimization platform that enables developers to integrate advanced decision intelligence into applications via APIs, SDKs, and a CLI. The platform offers tools such as Cloud API for HTTP integration, Python SDK, Nextpipe for workflow orchestration, and Nextroute for vehicle routing problems. Documentation and tutorials are available at docs.nextmv.io, helping teams accelerate model building, deployment, and scaling of optimization solutions across industries.
json_schemas:
- name: GetV1ApplicationsApplicationidEnsemblesEnsembleidResponse
  property_count: 8
  slug: nextmv-get-v1-applications-applicationid-ensembles-ensembleid-response
- name: GetV1ApplicationsApplicationidRunsRunidEnsembleResponse
  property_count: 8
  slug: nextmv-get-v1-applications-applicationid-runs-runid-ensemble-response
- name: PatchV1ApplicationsApplicationidEnsemblesEnsembleidResponse
  property_count: 8
  slug: nextmv-patch-v1-applications-applicationid-ensembles-ensembleid-response
- name: PostV1ApplicationsApplicationidEnsemblesRequest
  property_count: 5
  slug: nextmv-post-v1-applications-applicationid-ensembles-request
- name: PutV1ApplicationsApplicationidInstancesInstanceidRequest
  property_count: 9
  slug: nextmv-put-v1-applications-applicationid-instances-instanceid-request
- name: PutV1ApplicationsApplicationidInstancesInstanceidResponse
  property_count: 9
  slug: nextmv-put-v1-applications-applicationid-instances-instanceid-response
jsonld:
- class_count: 15
  name: Nextmv Context
  property_count: 28
  slug: nextmv-context
layout: provider
modified: '2026-12-17'
name: Nextmv
nav: Providers
network: true
overview: 'Nextmv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Optimization, Decision Intelligence, and SDK.


  The Nextmv catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nextmv''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nextmv API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: nextmv-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 53.6
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nextmv Authentication
  slug: nextmv-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nextmv Domain Security
  slug: nextmv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextmv
tags:
- Company
- Optimization
- Decision Intelligence
- SDK
website: https://www.nextmv.io
---
