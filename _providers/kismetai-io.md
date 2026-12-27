---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://kismetai.io
  baseurl_source: declared
  description: Kismet for Unreal Engine API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Kismet for Unreal Engine API
  slug: kismetai-io-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/kismetai-io/rules/kismetai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kismetai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kismetai-io/json-ld/kismetai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kismetai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kismetai-io/vocabulary/kismetai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kismetai-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kismetai-io/data-model/kismetai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kismetai-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kismetai-io/authentication/kismetai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kismetai-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kismetai-io/conformance/kismetai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kismetai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kismetai-io/llms/kismetai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kismetai-io-llms.txt
- group: other
  href: https://artifacts.apis.io/kismetai-io/hosts/kismetai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kismetai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kismetai-io/vendors/kismetai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kismetai-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kismetai.io/terms
- group: auth
  title: ''
  type: Security
  url: https://kismetai.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://kismetai.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kismetai.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kismetai.io/pricing
- group: start
  title: ''
  type: Login
  url: https://kismetai.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/kismetai-io/Kismet/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://kismetai.io/guides/unreal-engine-mcp-server
- group: docs
  title: ''
  type: Documentation
  url: https://dev.kismetai.io/
- group: auth
  href: https://artifacts.apis.io/kismetai-io/security/kismetai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kismetai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kismetai.io/
created: '2026-12-25'
description: Kismet is an open‑source AI agent plugin for Unreal Engine that enables developers to integrate large language model capabilities directly into the editor. It works with Blueprints, materials, UI, animation, and C++ code, providing a local MCP server for external agents. The project is free, community‑driven, and supports multiple model providers such as Claude, Codex, and Cursor, with no account required.
image: https://kismetai.io/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 3
  slug: kismetai-io-post-mcp-request
jsonld:
- class_count: 1
  name: Kismetai Io Context
  property_count: 3
  slug: kismetai-io-context
layout: provider
modified: '2026-12-25'
name: Kismet for Unreal Engine
nav: Providers
network: true
overview: 'Kismet for Unreal Engine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Unreal Engine, Open Source, Plugins, and Developer Tools.


  The Kismet for Unreal Engine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kismet for Unreal Engine''s developer surface includes authentication, pricing, changelog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Kismet for Unreal Engine API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: kismetai-io-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 32.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 28.6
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kismet for Unreal Engine Authentication
  slug: kismetai-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kismet for Unreal Engine Domain Security
  slug: kismetai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kismetai-io
tags:
- Artificial Intelligence
- Unreal Engine
- Open Source
- Plugins
- Developer Tools
website: https://kismetai.io/
---
