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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Engine & APIC Reference provides interaction details for Kurtosis platform
  name: Kurtosis Engine API
  slug: kurtosis-engine-api
- description: Kurtosis API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Kurtosis API
  slug: kurtosis-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/kurtosis/rules/kurtosis-rules.yml
  title: ''
  type: Spectral
  url: rules/kurtosis-rules.yml
- group: design
  href: https://artifacts.apis.io/kurtosis/json-ld/kurtosis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kurtosis-context.jsonld
- group: design
  href: https://artifacts.apis.io/kurtosis/vocabulary/kurtosis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kurtosis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kurtosis/data-model/kurtosis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kurtosis-data-model.yml
- group: design
  href: https://artifacts.apis.io/kurtosis/conformance/kurtosis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kurtosis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kurtosis/llms/kurtosis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kurtosis-llms.txt
- group: other
  href: https://artifacts.apis.io/kurtosis/hosts/kurtosis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kurtosis-hosts.yml
- group: other
  href: https://artifacts.apis.io/kurtosis/vendors/kurtosis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kurtosis-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kurtosis-tech
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kurtosis.com/whats-new
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kurtosis.com/
- group: auth
  href: https://artifacts.apis.io/kurtosis/security/kurtosis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kurtosis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kurtosis.com
coverage:
  checked: '2026-12-05'
  detail: Docs are public but no OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found despite probing known endpoints.
  evidence:
  - status: 404
    url: https://api.kurtosis.com/openapi.json
  - status: 404
    url: https://api.kurtosis.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kurtosis provides an open‑source development environment engine for blockchain infrastructure. It enables teams to define, launch, and manage modular blockchain stacks using Docker‑Compose‑like configurations, accelerating testing, CI/CD pipelines, and multi‑chain deployments. The platform offers a package catalog, quick‑start guides, and integrations with popular blockchain projects, fostering rapid prototyping and production‑grade deployments.
json_schemas:
- name: GetResponse
  property_count: 4
  slug: kurtosis-get-response
- name: PostActorRequest
  property_count: 2
  slug: kurtosis-post-actor-request
- name: PostRequest
  property_count: 2
  slug: kurtosis-post-request
- name: PostResponse
  property_count: 4
  slug: kurtosis-post-response
jsonld:
- class_count: 4
  name: Kurtosis Context
  property_count: 4
  slug: kurtosis-context
layout: provider
modified: '2026-12-05'
name: Kurtosis
nav: Providers
network: true
overview: 'Kurtosis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Open Source, DevOps, Infrastructure, and Platform.


  The Kurtosis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kurtosis'' developer surface includes changelog, documentation, and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Kurtosis API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: kurtosis-rules
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kurtosis/kurtosis-2026-12-08T223625.png
security:
- kind: domain-security
  name: Kurtosis Domain Security
  slug: kurtosis-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kurtosis
tags:
- Blockchain
- Open Source
- DevOps
- Infrastructure
- Platform
website: https://www.kurtosis.com
---
