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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ping a Place Agentic Access
  operation_count: 7
  slug: pingaplace-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Answer API from Ping a Place, for answer.
  name: Ping a Place Answer API
  slug: pingaplace-com-answer-api
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Ask API from Ping a Place, for ask.
  name: Ping a Place Ask API
  slug: pingaplace-com-ask-api
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Compare API from Ping a Place, for compare.
  name: Ping a Place Compare API
  slug: pingaplace-com-compare-api
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Coverage API from Ping a Place, for coverage.
  name: Ping a Place Coverage API
  slug: pingaplace-com-coverage-api
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Places API from Ping a Place, for places.
  name: Ping a Place Places API
  slug: pingaplace-com-places-api
- baseURL: https://pingaplace.com
  baseurl_source: declared
  description: The Search API from Ping a Place, for search.
  name: Ping a Place Search API
  slug: pingaplace-com-search-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/pingaplace-com/agentic-access/pingaplace-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pingaplace-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/rules/pingaplace-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pingaplace-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/json-ld/pingaplace-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pingaplace-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pingaplace-com/vocabulary/pingaplace-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pingaplace-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pingaplace-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/data-model/pingaplace-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingaplace-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/conventions/pingaplace-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingaplace-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pingaplace-com/lifecycle/pingaplace-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pingaplace-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/lifecycle/pingaplace-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pingaplace-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/errors/pingaplace-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pingaplace-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pingaplace-com/conformance/pingaplace-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingaplace-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/pingaplace-com/overlays/pingaplace-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pingaplace-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pingaplace-com/llms/pingaplace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingaplace-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pingaplace-com/mcp/pingaplace-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pingaplace-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pingaplace-com/mcp/pingaplace-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pingaplace-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pingaplace-com/well-known/pingaplace-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pingaplace-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pingaplace-com/hosts/pingaplace-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pingaplace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pingaplace-com/vendors/pingaplace-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pingaplace-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pingaplace-com/security/pingaplace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingaplace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pingaplace.com
- group: docs
  title: ''
  type: Documentation
  url: https://pingaplace.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://pingaplace.com/connect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingaplace.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingaplace.com/privacy
created: '2026-12-24'
description: Ping a Place (pingaplace.com) publishes timestamped live observations for named public places, including subway and commuter train waits, bike-share bike and dock availability in New York, Boston, Chicago, Washington DC and the Bay Area, airport notices and weather, marine and water conditions, and traffic. Each reading carries its source and update time. Access is through a public HTTP API described by an OpenAPI document (for example /v1/ask and /v1/compare) and a remote MCP server over Streamable HTTP that needs no API key.
image: https://pingaplace.com/icon.svg
json_schemas:
- name: Charging
  property_count: 5
  slug: pingaplace-com-charging
- name: Estimate
  property_count: 6
  slug: pingaplace-com-estimate
- name: Measurement
  property_count: 24
  slug: pingaplace-com-measurement
- name: Parking
  property_count: 8
  slug: pingaplace-com-parking
- name: RelatedReading
  property_count: 30
  slug: pingaplace-com-related-reading
- name: TransitBoard
  property_count: 6
  slug: pingaplace-com-transit-board
jsonld:
- class_count: 8
  name: Pingaplace Com Context
  property_count: 86
  slug: pingaplace-com-context
layout: provider
mcp_servers:
- description: Remote MCP server published by Ping a Place over Streamable HTTP, documented in llms.txt and the agent kit page as requiring no authentication. Five read-only tools return timestamped local observatio
  name: Ping a Place MCP server
  slug: ping-a-place-mcp-server
modified: '2026-12-24'
name: Ping a Place
nav: Providers
network: true
overview: 'Ping a Place publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Answer API, Ask API, Compare API, and 3 more. Tagged areas include Company, Transit, Bike Share, Real-Time Data, and Mobility.


  The Ping a Place catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ping a Place''s developer surface includes documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: Ping a Place Plans Pricing
  plan_count: 0
  slug: pingaplace-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Ping a Place Rate Limits
  slug: pingaplace-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Ping a Place API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: pingaplace-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ping a Place Authentication
  slug: pingaplace-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ping a Place Domain Security
  slug: pingaplace-com-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: ask-a-place
  slug: pingaplace-com-ask-a-place
  url: https://artifacts.apis.io/pingaplace-com/skills/pingaplace-com-ask-a-place.md
- name: compare-bike-areas
  slug: pingaplace-com-compare-bike-areas
  url: https://artifacts.apis.io/pingaplace-com/skills/pingaplace-com-compare-bike-areas.md
- name: find-coverage
  slug: pingaplace-com-find-coverage
  url: https://artifacts.apis.io/pingaplace-com/skills/pingaplace-com-find-coverage.md
slug: pingaplace-com
tags:
- Company
- Transit
- Bike Share
- Real-Time Data
- Mobility
- Location Data
- MCP
- Open Data
website: https://pingaplace.com
---
