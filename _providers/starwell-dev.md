---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Starwell Agentic Access
  operation_count: 14
  slug: starwell-dev-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Answer API from Starwell — 1 operation(s) for answer.
  name: Starwell Answer API
  slug: starwell-dev-answer-api
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Catalog API from Starwell — 1 operation(s) for catalog.
  name: Starwell Catalog API
  slug: starwell-dev-catalog-api
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Mcp API from Starwell — 1 operation(s) for mcp.
  name: Starwell MCP API
  slug: starwell-dev-mcp-api
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Monitors API from Starwell — 2 operation(s) for monitors.
  name: Starwell Monitors API
  slug: starwell-dev-monitors-api
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Sources API from Starwell — 7 operation(s) for sources.
  name: Starwell Sources API
  slug: starwell-dev-sources-api
- baseURL: https://starwell.dev/api/starwell
  baseurl_source: declared
  description: The Starwell API API from Starwell — 1 operation(s) for starwell api.
  name: Starwell Starwell API
  slug: starwell-dev-starwell-api-api
artifact_total: 20
asyncapis:
- description: ''
  name: Starwell Dev Webhooks
  slug: starwell-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/starwell-dev/capabilities/starwell-dev-capability-edges.yml
  title: Starwell Business Capability Map
  type: CapabilityMap
  url: capabilities/starwell-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/starwell-dev/agentic-access/starwell-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starwell-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/starwell-dev/plans/starwell-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starwell-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/rules/starwell-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/starwell-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/json-ld/starwell-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starwell-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/starwell-dev/vocabulary/starwell-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starwell-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/asyncapi/starwell-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/starwell-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/data-model/starwell-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starwell-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/errors/starwell-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starwell-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starwell-dev/conformance/starwell-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starwell-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starwell-dev/llms/starwell-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starwell-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/starwell-dev/mcp/starwell-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/starwell-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/starwell-dev/hosts/starwell-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starwell-dev-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://starwell.dev/account/login
- group: docs
  title: ''
  type: APIReference
  url: https://starwell.dev/changelog
- group: auth
  href: https://artifacts.apis.io/starwell-dev/authentication/starwell-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starwell-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/starwell-dev/security/starwell-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starwell-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starwell.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://starwell.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://starwell.dev/pricing
- group: company
  title: ''
  type: About
  url: https://starwell.dev/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starwell.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starwell.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://starwell.dev/status
created: '2026-11-25'
description: Starwell provides a verified data layer for AI agents, offering harmonized official statistics from multiple sources via a single REST API and MCP server. Each data point includes provenance, verification status, and citations to the original tables. The platform supports live queries, computed answers, and webhooks for data updates, while respecting licensing restrictions by excluding non-redistributable series.
image: https://starwell.dev/starwell-og.png
json_schemas:
- name: CatalogEntry
  property_count: 19
  slug: starwell-dev-catalog-entry
- name: License
  property_count: 5
  slug: starwell-dev-license
- name: Monitor
  property_count: 9
  slug: starwell-dev-monitor
- name: Observation
  property_count: 7
  slug: starwell-dev-observation
- name: Provenance
  property_count: 5
  slug: starwell-dev-provenance
- name: Verification
  property_count: 2
  slug: starwell-dev-verification
jsonld:
- class_count: 8
  name: Starwell Dev Context
  property_count: 46
  slug: starwell-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at starwell.dev.
  name: Starwell MCP Server
  slug: starwell-dev-mcp-yml
modified: '2026-11-25'
name: Starwell
nav: Providers
network: true
overview: 'Starwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Answer API, Catalog API, MCP API, and 3 more. Tagged areas include Data, Artificial Intelligence, Statistics, and Open Data.


  The Starwell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Starwell''s developer surface includes API reference, authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Starwell Plans Pricing
  plan_count: 4
  slug: starwell-dev-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Starwell API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: starwell-dev-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 13.3
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Starwell Authentication
  slug: starwell-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Starwell Domain Security
  slug: starwell-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: starwell-dev
tags:
- Data
- Artificial Intelligence
- Statistics
- Open Data
website: https://starwell.dev/
---
