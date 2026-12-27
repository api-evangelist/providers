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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Setix Ltd Agentic Access
  operation_count: 3
  slug: setix-dev-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.setix.dev
  baseurl_source: declared
  description: Download + verify the optional MCP server bundle.
  name: Setix Ltd Bootstrap API
  slug: setix-dev-bootstrap-api
- baseURL: https://mcp.setix.dev
  baseurl_source: declared
  description: The single commerce endpoint.
  name: Setix Ltd Invoke API
  slug: setix-dev-invoke-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/setix-dev/capabilities/setix-dev-capability-edges.yml
  title: Setix Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/setix-dev-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://setix.dev/llms.txt
- group: agent
  href: https://artifacts.apis.io/setix-dev/agentic-access/setix-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/setix-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/setix-dev/rules/setix-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/setix-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/setix-dev/json-ld/setix-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/setix-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/setix-dev/vocabulary/setix-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/setix-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/setix-dev/data-model/setix-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/setix-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/setix-dev/authentication/setix-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/setix-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/setix-dev/errors/setix-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/setix-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/setix-dev/conformance/setix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/setix-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/setix-dev/llms/setix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/setix-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/setix-dev/hosts/setix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/setix-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/setix-dev/vendors/setix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/setix-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://setix.dev/docs/runbooks/pricing-and-strategy
- group: auth
  href: https://artifacts.apis.io/setix-dev/security/setix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://setix.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://setix.dev/docs/index.md
- group: start
  title: ''
  type: GettingStarted
  url: https://setix.dev/skills/00b-quickstart-mcp.md
- group: agent
  title: ''
  type: WellKnown
  url: https://setix.dev/.well-known/setix-capabilities
created: '2026-11-24'
description: Setix Ltd operates the Setix Web 4.0 Commerce Operating System, providing an AI‑agent‑first MCP (Machine‑Callable‑Protocol) interface for trade lifecycle automation. The devnet cluster (setix.dev) is offline since August 2026, with documentation hosted at setix.dev and a public‑beta cluster at setix.ai. Setix focuses on protocol‑driven commerce without requiring SDKs, targeting AI agents and developers.
image: https://setix.dev/og.png
json_schemas:
- name: InvokeRequest
  property_count: 2
  slug: setix-dev-invoke-request
- name: InvokeResponse
  property_count: 2
  slug: setix-dev-invoke-response
jsonld:
- class_count: 2
  name: Setix Dev Context
  property_count: 4
  slug: setix-dev-context
layout: provider
modified: '2026-11-24'
name: Setix Ltd
nav: Providers
network: true
overview: 'Setix Ltd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Bootstrap API and Invoke API. Tagged areas include Artificial Intelligence, Commerce, Protocol, MCP, and Web4.0.


  The Setix Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Setix Ltd''s developer surface includes API reference, authentication, pricing, documentation, getting-started guide, and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Setix Ltd API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: setix-dev-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Setix Ltd Authentication
  slug: setix-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Setix Ltd Domain Security
  slug: setix-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: setix-dev
tags:
- Artificial Intelligence
- Commerce
- Protocol
- MCP
- Web4.0
website: https://setix.dev/
---
