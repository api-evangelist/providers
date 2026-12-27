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
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public HTTP API providing llms.txt and searchable documentation as described in the reference pages.
  name: LLM Reference HTTP API
  slug: llm-reference-http-api
- baseURL: https://api.llmref.org
  baseurl_source: declared
  description: 'LLM Reference API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LLM Reference API
  slug: llmref-org-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/llmref-org/rules/llmref-org-rules.yml
  title: ''
  type: Spectral
  url: rules/llmref-org-rules.yml
- group: design
  href: https://artifacts.apis.io/llmref-org/json-ld/llmref-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llmref-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/llmref-org/vocabulary/llmref-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llmref-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llmref-org/data-model/llmref-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llmref-org-data-model.yml
- group: build
  href: https://artifacts.apis.io/llmref-org/cli/llmref-org-cli.yml
  title: ''
  type: CLI
  url: cli/llmref-org-cli.yml
- group: auth
  href: https://artifacts.apis.io/llmref-org/authentication/llmref-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llmref-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/llmref-org/conformance/llmref-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llmref-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/llmref-org/hosts/llmref-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmref-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/llmref-org/vendors/llmref-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llmref-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/llmref-org/security/llmref-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmref-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmref.org/
- group: docs
  title: ''
  type: Documentation
  url: https://llmref.org/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://llmref.org/start/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://llmref.org/reference/http-api/
created: '2026-11-17'
description: LLM Reference provides versioned, model‑ready documentation and semantic search for AI tools. It offers a free public API at api.llmref.org that returns llms.txt, searchable chunks, and SDKs, enabling deterministic, reproducible access to library documentation without stale training data. The service is open‑source, built by Reclear.io, and includes an MCP server, CLI, and SDKs for easy integration.
json_schemas:
- name: GetV1ProjectsResponse
  property_count: 4
  slug: llmref-org-get-v1-projects-response
- name: GetV1ResolveResponse
  property_count: 4
  slug: llmref-org-get-v1-resolve-response
- name: PostV1DocumentationReportsRequest
  property_count: 4
  slug: llmref-org-post-v1-documentation-reports-request
- name: PostV1DocumentationReportsResponse
  property_count: 3
  slug: llmref-org-post-v1-documentation-reports-response
- name: PostV1SearchRequest
  property_count: 5
  slug: llmref-org-post-v1-search-request
- name: PostV1SearchSemanticRequest
  property_count: 5
  slug: llmref-org-post-v1-search-semantic-request
jsonld:
- class_count: 10
  name: Llmref Org Context
  property_count: 21
  slug: llmref-org-context
layout: provider
modified: '2026-11-17'
name: LLM Reference
nav: Providers
network: true
overview: 'LLM Reference is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Documentation, Open Source, Search, and Versioning.


  The LLM Reference catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LLM Reference''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, and 9 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: LLM Reference API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: llmref-org-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 25.0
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llmref-org/llmref-org-2026-12-08T225039.png
security:
- kind: authentication
  name: LLM Reference Authentication
  slug: llmref-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LLM Reference Domain Security
  slug: llmref-org-domain-security
  summary_line: TLSv1.3
slug: llmref-org
tags:
- Artificial Intelligence
- Documentation
- Open Source
- Search
- Versioning
website: https://llmref.org/
---
