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
  band: agent-ready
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
    idempotency: verified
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ResolveMesh Agentic Access
  operation_count: 11
  slug: resolvemesh-com-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- baseURL: https://resolvemesh.com
  baseurl_source: declared
  description: Stripe-hosted subscription sessions.
  name: ResolveMesh Billing API
  slug: resolvemesh-com-billing-api
- baseURL: https://resolvemesh.com
  baseurl_source: declared
  description: Source-backed client and hosted-tool requirements.
  name: ResolveMesh Compatibility intelligence API
  slug: resolvemesh-com-compatibility-intelligence-api
- baseURL: https://resolvemesh.com
  baseurl_source: declared
  description: Public, privacy-thresholded unmet demand.
  name: ResolveMesh Demand intelligence API
  slug: resolvemesh-com-demand-intelligence-api
- baseURL: https://resolvemesh.com
  baseurl_source: declared
  description: Service health and readiness.
  name: ResolveMesh Operations API
  slug: resolvemesh-com-operations-api
- baseURL: https://resolvemesh.com
  baseurl_source: declared
  description: Capability resolution and outcomes.
  name: ResolveMesh Resolution API
  slug: resolvemesh-com-resolution-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/resolvemesh-com/capabilities/resolvemesh-com-capability-edges.yml
  title: ResolveMesh Business Capability Map
  type: CapabilityMap
  url: capabilities/resolvemesh-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/resolvemesh-com/agentic-access/resolvemesh-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resolvemesh-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/rules/resolvemesh-com-rules.yml
  title: ''
  type: Spectral
  url: rules/resolvemesh-com-rules.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/json-ld/resolvemesh-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resolvemesh-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/vocabulary/resolvemesh-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resolvemesh-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/resolvemesh-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/data-model/resolvemesh-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resolvemesh-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/resolvemesh-com/changelog/resolvemesh-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/resolvemesh-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/conventions/resolvemesh-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/resolvemesh-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/conventions/resolvemesh-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resolvemesh-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/errors/resolvemesh-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resolvemesh-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resolvemesh-com/conformance/resolvemesh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resolvemesh-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resolvemesh-com/llms/resolvemesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resolvemesh-com-llms.txt
- group: other
  href: https://artifacts.apis.io/resolvemesh-com/hosts/resolvemesh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resolvemesh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resolvemesh-com/vendors/resolvemesh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resolvemesh-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/resolvemesh-com/packages/resolvemesh-com-packages.yml
  title: ''
  type: Packages
  url: packages/resolvemesh-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolvemesh.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://resolvemesh.com/support
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@resolvemesh/sdk
- group: auth
  href: https://artifacts.apis.io/resolvemesh-com/authentication/resolvemesh-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resolvemesh-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/resolvemesh-com/security/resolvemesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolvemesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resolvemesh.com/
- group: docs
  title: ''
  type: Documentation
  url: https://resolvemesh.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolv...
created: '2026-11-23'
description: ResolveMesh provides capability routing for AI agents, offering a neutral fallback service that ranks and connects agents to manually approved read‑only tools across MCP, A2A, and REST. It supplies a free compatibility catalog, detailed integration guides, and subscription plans for scaling resolution volume, enabling agents to retrieve missing capabilities without exposing sensitive data.
image: https://resolvemesh.com/og.png
json_schemas:
- name: CompatibilityChange
  property_count: 14
  slug: resolvemesh-com-compatibility-change
- name: CompatibilityResponse
  property_count: 7
  slug: resolvemesh-com-compatibility-response
- name: GapClusterListResponse
  property_count: 2
  slug: resolvemesh-com-gap-cluster-list-response
- name: GapCluster
  property_count: 13
  slug: resolvemesh-com-gap-cluster
- name: ResolutionRequest
  property_count: 5
  slug: resolvemesh-com-resolution-request
- name: ResolutionResponse
  property_count: 3
  slug: resolvemesh-com-resolution-response
jsonld:
- class_count: 13
  name: Resolvemesh Com Context
  property_count: 52
  slug: resolvemesh-com-context
layout: provider
modified: '2026-11-23'
name: ResolveMesh
nav: Providers
network: true
overview: 'ResolveMesh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Compatibility intelligence API, Demand intelligence API, and 2 more. Tagged areas include Artificial Intelligence, Capability Routing, Integration, Compatibility, and Open Source.


  The ResolveMesh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ResolveMesh''s developer surface includes changelog, support, authentication, documentation, and 20 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ResolveMesh API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: resolvemesh-com-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ResolveMesh Authentication
  slug: resolvemesh-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ResolveMesh Domain Security
  slug: resolvemesh-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: resolvemesh-com
tags:
- Artificial Intelligence
- Capability Routing
- Integration
- Compatibility
- Open Source
website: https://resolvemesh.com/
---
