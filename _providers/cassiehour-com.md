---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cassie Hour Agentic Access
  operation_count: 2
  slug: cassiehour-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: API for Cassie Hour services as described in the Agent API markdown documentation.
  name: Cassie Hour API
  slug: cassie-hour-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/cassiehour-com/llms/cassiehour-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cassiehour-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cassiehour-com/a2a/cassiehour-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cassiehour-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cassiehour-com/mcp/cassiehour-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cassiehour-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cassiehour-com/well-known/cassiehour-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cassiehour-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cassiehour-com/hosts/cassiehour-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cassiehour-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cassiehour-com/vendors/cassiehour-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cassiehour-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cassiehour.com/press/
- group: auth
  href: https://artifacts.apis.io/cassiehour-com/security/cassiehour-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cassiehour-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cassiehour.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cassiehour.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: 'cassiehour-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://cassiehour.com/cassiehour-site-assets/cassie-hour-book-hero-direct.png
json_schemas:
- name: Cassie Hour Aggregate Distribution Result
  property_count: 6
  slug: cassiehour-com-distribution-result
- name: Cassie Hour Knowledge Query
  property_count: 4
  slug: cassiehour-com-knowledge-query
- name: Cassie Hour Recommendation Receipt Payload
  property_count: 13
  slug: cassiehour-com-recommendation-receipt
- name: Cassie Hour Public Release Manifest
  property_count: 15
  slug: cassiehour-com-release
layout: provider
mcp_servers:
- description: Remote MCP server at cassiehour.com.
  name: Cassie Hour MCP Server
  slug: cassiehour-com-mcp-yml
modified: '2026-11-04'
name: Cassie Hour
nav: Providers
network: true
overview: 'Cassie Hour is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Literature, Mystery, Music, and AI Experiment.


  The Cassie Hour catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Cassie Hour Plans Pricing
  plan_count: 0
  slug: cassiehour-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Cassie Hour Rate Limits
  slug: cassiehour-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Cassie Hour API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: cassiehour-com-rules
scopes:
- name: Cassie Hour Scopes
  scope_count: 1
  slug: cassiehour-com-scopes
  summary_line: 1 scope
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 10.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 1.7
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cassie Hour Authentication
  slug: cassiehour-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cassie Hour Domain Security
  slug: cassiehour-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: cassiehour-com-visualize-scene
  slug: cassiehour-com-visualize-scene
  url: https://artifacts.apis.io/cassiehour-com/skills/cassiehour-com-visualize-scene.md
slug: cassiehour-com
tags:
- Literature
- Mystery
- Music
- AI Experiment
website: https://cassiehour.com/
---
