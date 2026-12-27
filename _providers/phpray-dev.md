---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for PHPRay collector and cloud service
  name: PHPRay API
  slug: phpray-api
- baseURL: https://app.phpray.dev
  baseurl_source: declared
  description: 'PHPRay API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PHPRay API
  slug: phpray-dev-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/phpray-dev/capabilities/phpray-dev-capability-edges.yml
  title: PHPRay Business Capability Map
  type: CapabilityMap
  url: capabilities/phpray-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/phpray-dev/plans/phpray-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phpray-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phpray-dev/rules/phpray-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/phpray-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/phpray-dev/json-ld/phpray-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phpray-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/phpray-dev/vocabulary/phpray-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phpray-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phpray-dev/data-model/phpray-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phpray-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/phpray-dev/cli/phpray-dev-cli.yml
  title: ''
  type: CLI
  url: cli/phpray-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/phpray-dev/conformance/phpray-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phpray-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phpray-dev/llms/phpray-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phpray-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/phpray-dev/mcp/phpray-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phpray-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/phpray-dev/hosts/phpray-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phpray-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/phpray-dev/vendors/phpray-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phpray-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://phpray.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phpray.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://phpray.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://phpray.dev/en/docs/install/quickstart
- group: auth
  href: https://artifacts.apis.io/phpray-dev/security/phpray-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phpray-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phpray.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://phpray.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://phpray.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://phpray.dev/blog
- group: operate
  title: ''
  type: FAQ
  url: https://phpray.dev/faq
created: '2026-11-20'
description: PHPRay provides open‑source tools for PHP request tracing, SQL query diagnostics and WordPress component analysis. It offers a local collector and optional cloud service to capture per‑request performance data, helping developers identify bottlenecks and improve application observability.
image: https://phpray.dev/img/share-plugins.png
json_schemas:
- name: GetApiV1HealthResponse
  property_count: 5
  slug: phpray-dev-get-api-v1-health-response
- name: GetV1HealthResponse
  property_count: 5
  slug: phpray-dev-get-v1-health-response
- name: PostV1AggregatesRequest
  property_count: 5
  slug: phpray-dev-post-v1-aggregates-request
- name: PostV1AggregatesResponse
  property_count: 3
  slug: phpray-dev-post-v1-aggregates-response
- name: PostV1ControlAckRequest
  property_count: 1
  slug: phpray-dev-post-v1-control-ack-request
- name: PostV1TracesRequest
  property_count: 4
  slug: phpray-dev-post-v1-traces-request
jsonld:
- class_count: 7
  name: Phpray Dev Context
  property_count: 18
  slug: phpray-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at phpray.dev.
  name: PHPRay MCP Server
  slug: phpray-dev-mcp-yml
modified: '2026-11-20'
name: PHPRay
nav: Providers
network: true
overview: 'PHPRay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include PHP, Observability, Tracing, Diagnostics, and Open Source.


  The PHPRay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PHPRay''s developer surface includes CLI, getting-started guide, documentation, pricing, engineering blog, FAQ, and 16 more developer resources.'
plans:
- name: PHPRay Plans Pricing
  plan_count: 6
  slug: phpray-dev-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: PHPRay API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: phpray-dev-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 34.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PHPRay Domain Security
  slug: phpray-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phpray-dev
tags:
- PHP
- Observability
- Tracing
- Diagnostics
- Open Source
website: https://phpray.dev/
---
