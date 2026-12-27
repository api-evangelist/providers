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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Openhook Agentic Access
  operation_count: 5
  slug: openhook-dev-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://openhook.dev
  baseurl_source: declared
  description: The Channel Files API from Openhook — 2 operation(s) for channel files.
  name: Openhook Channel Files API
  slug: openhook-dev-channel-files-api
- baseURL: https://openhook.dev
  baseurl_source: declared
  description: The Channels API from Openhook — 1 operation(s) for channels.
  name: Openhook Channels API
  slug: openhook-dev-channels-api
- baseURL: https://openhook.dev
  baseurl_source: declared
  description: The Health API from Openhook — 1 operation(s) for health.
  name: Openhook Health API
  slug: openhook-dev-health-api
- baseURL: https://openhook.dev
  baseurl_source: declared
  description: The Tools API from Openhook — 1 operation(s) for tools.
  name: Openhook Tools API
  slug: openhook-dev-tools-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/openhook-dev/capabilities/openhook-dev-capability-edges.yml
  title: Openhook Business Capability Map
  type: CapabilityMap
  url: capabilities/openhook-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openhook-dev/agentic-access/openhook-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openhook-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openhook-dev/rules/openhook-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/openhook-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/openhook-dev/json-ld/openhook-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openhook-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/openhook-dev/vocabulary/openhook-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openhook-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openhook-dev/data-model/openhook-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openhook-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/openhook-dev/errors/openhook-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openhook-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openhook-dev/conformance/openhook-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openhook-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openhook-dev/llms/openhook-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openhook-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/openhook-dev/mcp/openhook-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openhook-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openhook-dev/well-known/openhook-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openhook-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/openhook-dev/hosts/openhook-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openhook-dev-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openhook.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://openhook.dev/docs
- group: auth
  href: https://artifacts.apis.io/openhook-dev/authentication/openhook-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openhook-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openhook-dev/security/openhook-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhook-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openhook.dev/
created: '2026-11-19'
description: 'openhook-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://openhook.dev/assets/og-image.png
json_schemas:
- name: ChannelCall
  property_count: 15
  slug: openhook-dev-channel-call
- name: FileAccess
  property_count: 1
  slug: openhook-dev-file-access
- name: Success
  property_count: 2
  slug: openhook-dev-success
jsonld:
- class_count: 4
  name: Openhook Dev Context
  property_count: 20
  slug: openhook-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at openhook.dev.
  name: Openhook MCP Server
  slug: openhook-dev-mcp-yml
modified: '2026-11-19'
name: Openhook
nav: Providers
network: true
overview: 'Openhook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Channel Files API, Channels API, Health API, and 1 more. Tagged areas include AI Agents, Relay, Open Source, and Private channel.


  The Openhook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Openhook''s developer surface includes API reference, authentication, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Openhook API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: openhook-dev-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.27
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Openhook Authentication
  slug: openhook-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Openhook Domain Security
  slug: openhook-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openhook-dev
tags:
- AI Agents
- Relay
- Open Source
- Private channel
website: https://openhook.dev/
---
