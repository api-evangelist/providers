---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides static outbound IP addresses via WireGuard tunnels for cloud workloads.
  name: AnchoredIP API
  slug: anchoredip-api
- baseURL: https://api.anchoredip.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: 'AnchoredIP API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AnchoredIP API
  slug: anchoredip-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/anchoredip-com/capabilities/anchoredip-com-capability-edges.yml
  title: AnchoredIP Business Capability Map
  type: CapabilityMap
  url: capabilities/anchoredip-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/anchoredip-com/plans/anchoredip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchoredip-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anchoredip-com/rules/anchoredip-com-rules.yml
  title: ''
  type: Spectral
  url: rules/anchoredip-com-rules.yml
- group: design
  href: https://artifacts.apis.io/anchoredip-com/json-ld/anchoredip-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anchoredip-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/anchoredip-com/vocabulary/anchoredip-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anchoredip-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anchoredip-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchoredip-com/data-model/anchoredip-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchoredip-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/anchoredip-com/errors/anchoredip-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchoredip-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchoredip-com/conformance/anchoredip-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchoredip-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anchoredip-com/llms/anchoredip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchoredip-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/anchoredip-com/mcp/anchoredip-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchoredip-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/anchoredip-com/hosts/anchoredip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anchoredip-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anchoredip.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anchoredip.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anchoredip.com/privacy
- group: auth
  href: https://artifacts.apis.io/anchoredip-com/security/anchoredip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchoredip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchoredip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://anchoredip.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anchoredip.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://anchoredip.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://anchoredip.com/order
- group: start
  title: ''
  type: Login
  url: https://anchoredip.com/leases
- group: start
  title: ''
  type: GettingStarted
  url: https://anchoredip.com/order
- group: commercial
  href: https://artifacts.apis.io/anchoredip-com/terms/anchoredip-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchoredip-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anchoredip-com/privacy/anchoredip-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anchoredip-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anchoredip-com/eligibility/anchoredip-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anchoredip-com-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.anchoredip.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AnchoredIP provides static outbound IP addresses (IPv4 and IPv6) via WireGuard tunnels for cloud workloads, enabling reliable allowlisting for APIs and services.
image: https://anchoredip.com/og-image.png
json_schemas:
- name: GetApiPlansResponseResponse
  property_count: 11
  slug: anchoredip-com-get-api-plans-response-response
- name: GetApiPlansResponse
  property_count: 11
  slug: anchoredip-com-get-api-plans-response
- name: PostApiLeasesAccesstokenTunnelsRequest
  property_count: 4
  slug: anchoredip-com-post-api-leases-accesstoken-tunnels-request
- name: PostApiLeasesAccesstokenTunnelsResponse
  property_count: 5
  slug: anchoredip-com-post-api-leases-accesstoken-tunnels-response
- name: PostApiLeasesRequest
  property_count: 4
  slug: anchoredip-com-post-api-leases-request
- name: PostApiLeasesResponse
  property_count: 5
  slug: anchoredip-com-post-api-leases-response
jsonld:
- class_count: 13
  name: Anchoredip Com Context
  property_count: 39
  slug: anchoredip-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.anchoredip.com.
  name: AnchoredIP MCP Server
  slug: anchoredip-com-mcp-yml
modified: '2026-11-01'
name: AnchoredIP
nav: Providers
network: true
overview: 'AnchoredIP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include StaticIP, Networking, Cloud, Wire Guard, and Outbound.


  The AnchoredIP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnchoredIP''s developer surface includes documentation, API reference, pricing, signup flow, getting-started guide, and 21 more developer resources.'
plans:
- name: AnchoredIP Plans Pricing
  plan_count: 4
  slug: anchoredip-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AnchoredIP API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: anchoredip-com-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 39.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 19.7
    contract_quality: 27.6
    developer_ergonomics: 34.2
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anchoredip-com/anchoredip-com-2026-12-08T192220.png
security:
- kind: authentication
  name: AnchoredIP Authentication
  slug: anchoredip-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AnchoredIP Domain Security
  slug: anchoredip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anchoredip-com
tags:
- StaticIP
- Networking
- Cloud
- Wire Guard
- Outbound
website: https://anchoredip.com/
---
