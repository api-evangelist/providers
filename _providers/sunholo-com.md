---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Holosun ApS API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Holosun ApS API
  slug: sunholo-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/sunholo-com/capabilities/sunholo-com-capability-edges.yml
  title: Holosun ApS Business Capability Map
  type: CapabilityMap
  url: capabilities/sunholo-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sunholo-com/rules/sunholo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sunholo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sunholo-com/json-ld/sunholo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sunholo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sunholo-com/vocabulary/sunholo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sunholo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sunholo-com/data-model/sunholo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunholo-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sunholo-com/cli/sunholo-com-cli.yml
  title: ''
  type: CLI
  url: cli/sunholo-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/sunholo-com/authentication/sunholo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunholo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sunholo-com/conformance/sunholo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunholo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunholo-com/llms/sunholo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunholo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sunholo-com/hosts/sunholo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunholo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunholo-com/vendors/sunholo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sunholo-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sunholo-data/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sunholo.com/
- group: auth
  href: https://artifacts.apis.io/sunholo-com/security/sunholo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunholo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunholo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sunholo.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.sunholo.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.sunholo.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sunholo.com/privacy.html
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.sunholo.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Holosun ApS (operating as Sunholo) provides AI engineering services, platforms, and solution architecture. Their offerings include AI virtual employees, decision budgeting tools, the AILANG suite for document intelligence, and customizable AI platforms for enterprises. The company focuses on production‑ready AI systems that integrate with data sources, scale with teams, and evolve with technology, targeting sectors such as legal tech, green energy, and document processing.
json_schemas:
- name: PostA2ATasksSendRequest
  property_count: 4
  slug: sunholo-com-post-a2-atasks-send-request
- name: PostA2ATasksSendResponse
  property_count: 4
  slug: sunholo-com-post-a2-atasks-send-response
- name: PostMcpMcpRequest
  property_count: 3
  slug: sunholo-com-post-mcp-mcp-request
- name: PostMcpRequest
  property_count: 4
  slug: sunholo-com-post-mcp-request
- name: PostMcpToolsRequest
  property_count: 3
  slug: sunholo-com-post-mcp-tools-request
- name: PostVacStreamingDemoSseResponse
  property_count: 2
  slug: sunholo-com-post-vac-streaming-demo-sse-response
jsonld:
- class_count: 13
  name: Sunholo Com Context
  property_count: 13
  slug: sunholo-com-context
layout: provider
modified: '2026-11-25'
name: Holosun ApS
nav: Providers
network: true
overview: 'Holosun ApS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Engineering, Document Processing, and Legal Tech.


  The Holosun ApS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Holosun ApS''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Holosun ApS API Rules
  rule_count: 32
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 1
  slug: sunholo-com-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 48.8
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 27.0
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
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Holosun ApS Authentication
  slug: sunholo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Holosun ApS Domain Security
  slug: sunholo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sunholo-com
tags:
- Artificial Intelligence
- Platform
- Engineering
- Document Processing
- Legal Tech
website: https://sunholo.com/
---
