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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Orange Peel Agentic Access
  operation_count: 3
  slug: orangepeel-to-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://orangepeel.to
  baseurl_source: declared
  description: The Health API from Orange Peel — 1 operation(s) for health.
  name: Orange Peel Health API
  slug: orangepeel-to-health-api
- baseURL: https://orangepeel.to
  baseurl_source: declared
  description: The Mcp API from Orange Peel — 1 operation(s) for mcp.
  name: Orange Peel MCP API
  slug: orangepeel-to-mcp-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/orangepeel-to/capabilities/orangepeel-to-capability-edges.yml
  title: Orange Peel Business Capability Map
  type: CapabilityMap
  url: capabilities/orangepeel-to-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orangepeel-to/agentic-access/orangepeel-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orangepeel-to-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orangepeel-to/plans/orangepeel-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orangepeel-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orangepeel-to/rules/orangepeel-to-rules.yml
  title: ''
  type: Spectral
  url: rules/orangepeel-to-rules.yml
- group: design
  href: https://artifacts.apis.io/orangepeel-to/errors/orangepeel-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orangepeel-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orangepeel-to/conformance/orangepeel-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orangepeel-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orangepeel-to/llms/orangepeel-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orangepeel-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/orangepeel-to/mcp/orangepeel-to-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orangepeel-to-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orangepeel-to/well-known/orangepeel-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orangepeel-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/orangepeel-to/hosts/orangepeel-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orangepeel-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/orangepeel-to/vendors/orangepeel-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orangepeel-to-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orangepeel.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orangepeel.to/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orangepeel.to/pricing
- group: auth
  href: https://artifacts.apis.io/orangepeel-to/security/orangepeel-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orangepeel-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orangepeel.to/
created: '2026-11-20'
description: Orange Peel is an independent intelligence publication that analyzes the Hermès quota‑bag game, providing users with a score that reflects their pre‑spend ratio, category mix, and proximity to acquiring a Birkin bag. The service offers a quick 60‑second assessment, market insights, and a pricing page, while clearly stating it is not affiliated with Hermès.
image: https://orangepeel.to/api/og
layout: provider
mcp_servers:
- description: Remote MCP server at orangepeel.to.
  name: Orange Peel MCP Server
  slug: orangepeel-to-mcp-yml
modified: '2026-11-20'
name: Orange Peel
nav: Providers
network: true
overview: 'Orange Peel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and MCP API. Tagged areas include Intelligence, Fashion, Hermès, Scoring, and Markets.


  The Orange Peel catalog on APIs.io includes 1 Spectral governance ruleset.


  Orange Peel''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: Orange Peel Plans Pricing
  plan_count: 2
  slug: orangepeel-to-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Orange Peel API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: orangepeel-to-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Orange Peel Domain Security
  slug: orangepeel-to-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: orangepeel-to
tags:
- Intelligence
- Fashion
- Hermès
- Scoring
- Markets
website: https://orangepeel.to/
---
