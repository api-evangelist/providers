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
    mcp_registry_listing: listed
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'EntRoute API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: EntRoute API
  slug: entroute-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/entroute-com/capabilities/entroute-com-capability-edges.yml
  title: EntRoute Business Capability Map
  type: CapabilityMap
  url: capabilities/entroute-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/entroute-com/rules/entroute-com-rules.yml
  title: ''
  type: Spectral
  url: rules/entroute-com-rules.yml
- group: design
  href: https://artifacts.apis.io/entroute-com/json-ld/entroute-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entroute-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/entroute-com/vocabulary/entroute-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entroute-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/entroute-com/data-model/entroute-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entroute-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/entroute-com/authentication/entroute-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entroute-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/entroute-com/conformance/entroute-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entroute-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entroute-com/llms/entroute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entroute-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/entroute-com/mcp/entroute-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entroute-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/entroute-com/hosts/entroute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entroute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entroute-com/vendors/entroute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entroute-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/entroute-com/packages/entroute-com-packages.yml
  title: ''
  type: SDKs
  url: packages/entroute-com-packages.yml
- group: build
  href: https://artifacts.apis.io/entroute-com/packages/entroute-com-packages.yml
  title: ''
  type: Packages
  url: packages/entroute-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://entroute.com/docs
- group: company
  title: ''
  type: Blog
  url: https://entroute.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://entroute.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.entroute.com</code
- group: auth
  href: https://artifacts.apis.io/entroute-com/security/entroute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entroute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entroute.com/
coverage:
  checked: '2026-11-06'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known locations.
  evidence:
  - status: 200
    url: https://entroute.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: EntRoute provides a machine‑first API discovery platform that helps AI agents find, verify, and monetize paid APIs. It offers quality‑ranked endpoint listings, x402 payment integration, and tools for developers to quickly integrate discovered services into their applications.
image: https://entroute.com/og-image.png
json_schemas:
- name: GetCapabilitiesResponse
  property_count: 4
  slug: entroute-com-get-capabilities-response
- name: PostCapabilitiesRequest
  property_count: 1
  slug: entroute-com-post-capabilities-request
- name: PostDiscoverRequest
  property_count: 4
  slug: entroute-com-post-discover-request
- name: PostDiscoverResponse
  property_count: 4
  slug: entroute-com-post-discover-response
- name: PostReportOutcomeRequest
  property_count: 4
  slug: entroute-com-post-report-outcome-request
- name: PostSubmitRequest
  property_count: 5
  slug: entroute-com-post-submit-request
jsonld:
- class_count: 6
  name: Entroute Com Context
  property_count: 16
  slug: entroute-com-context
layout: provider
mcp_servers:
- description: ''
  name: EntRoute MCP Server
  slug: entroute-com-mcp-yml
modified: '2026-11-06'
name: EntRoute
nav: Providers
network: true
overview: 'EntRoute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Discovery, Artificial Intelligence, and Payments.


  The EntRoute catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EntRoute''s developer surface includes authentication, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: EntRoute API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: entroute-com-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 46.5
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EntRoute Authentication
  slug: entroute-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EntRoute Domain Security
  slug: entroute-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entroute-com
tags:
- Company
- Discovery
- Artificial Intelligence
- Payments
website: https://entroute.com/
---
