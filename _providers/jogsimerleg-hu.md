---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JogsiMérleg Agentic Access
  operation_count: 7
  slug: jogsimerleg-hu-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- description: Magyar autósiskolák hivatalos vizsgamutatói (KAV VSM), címei és JogsiMérleg-indexe.
  name: JogsiMérleg API
  slug: jogsim-rleg
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/jogsimerleg-hu/agentic-access/jogsimerleg-hu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jogsimerleg-hu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jogsimerleg-hu/rules/jogsimerleg-hu-rules.yml
  title: ''
  type: Spectral
  url: rules/jogsimerleg-hu-rules.yml
- group: design
  href: https://artifacts.apis.io/jogsimerleg-hu/conformance/jogsimerleg-hu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jogsimerleg-hu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jogsimerleg-hu/llms/jogsimerleg-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jogsimerleg-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/jogsimerleg-hu/mcp/jogsimerleg-hu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jogsimerleg-hu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jogsimerleg-hu/well-known/jogsimerleg-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jogsimerleg-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/jogsimerleg-hu/hosts/jogsimerleg-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jogsimerleg-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/jogsimerleg-hu/vendors/jogsimerleg-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jogsimerleg-hu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jogsimerleg-hu/security/jogsimerleg-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jogsimerleg-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jogsimerleg.hu/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jogsimerleg.hu/.well-known/agent-skills/index.json
created: '2026-11-13'
description: 'jogsimerleg-hu is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://jogsimerleg.hu/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.jogsimerleg.hu.
  name: JogsiMérleg MCP Server
  slug: jogsimerleg-hu-mcp-yml
modified: '2026-11-13'
name: JogsiMérleg
nav: Providers
network: true
overview: 'JogsiMérleg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The JogsiMérleg catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: JogsiMérleg API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: jogsimerleg-hu-rules
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 13
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jogsimerleg-hu/jogsimerleg-hu-2026-12-08T221937.png
security:
- kind: domain-security
  name: JogsiMérleg Domain Security
  slug: jogsimerleg-hu-domain-security
  summary_line: TLSv1.3
slug: jogsimerleg-hu
tags:
- Company
website: https://jogsimerleg.hu/
---
