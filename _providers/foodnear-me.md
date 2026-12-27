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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'foodnear.me API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: foodnear.me API
  slug: foodnear-me-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/foodnear-me/capabilities/foodnear-me-capability-edges.yml
  title: foodnear.me Business Capability Map
  type: CapabilityMap
  url: capabilities/foodnear-me-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/foodnear-me/plans/foodnear-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foodnear-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foodnear-me/rules/foodnear-me-rules.yml
  title: ''
  type: Spectral
  url: rules/foodnear-me-rules.yml
- group: design
  href: https://artifacts.apis.io/foodnear-me/vocabulary/foodnear-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foodnear-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foodnear-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foodnear-me/conformance/foodnear-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foodnear-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foodnear-me/llms/foodnear-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodnear-me-llms.txt
- group: build
  href: https://artifacts.apis.io/foodnear-me/mcp/foodnear-me-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/foodnear-me-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/foodnear-me/mcp/foodnear-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foodnear-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foodnear-me/well-known/foodnear-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foodnear-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/foodnear-me/hosts/foodnear-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodnear-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodnear-me/vendors/foodnear-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodnear-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foodnear.me/terms
- group: operate
  title: ''
  type: Support
  url: https://foodnear.me/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foodnear.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://foodnear.me/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://foodnear.me/docs
- group: auth
  href: https://artifacts.apis.io/foodnear-me/security/foodnear-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodnear-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foodnear.me/
created: '2026-11-08'
description: Find allergy-aware places to eat in Miami and Jacksonville — curated kitchen notes, hours when we have them, no ads. AI-native restaurant discovery infrastructure. Menu Protocol and Agent Discovery Optimization for the agentic web.
image: https://foodnear.me/opengraph-image?83cc061234cf893c
layout: provider
mcp_servers:
- description: Remote MCP server at foodnear.me.
  name: foodnear.me MCP Server
  slug: foodnear-me-mcp-yml
modified: '2026-11-08'
name: foodnear.me
nav: Providers
network: true
overview: 'foodnear.me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Restaurant, Allergy-aware, Miami, and Jacksonville.


  The foodnear.me catalog on APIs.io includes 1 Spectral governance ruleset.


  foodnear.me''s developer surface includes support, pricing, API reference, and 16 more developer resources.'
plans:
- name: foodnear.me Plans Pricing
  plan_count: 4
  slug: foodnear-me-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: foodnear.me API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: foodnear-me-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 25.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foodnear-me/foodnear-me-2026-12-08T210350.png
security:
- kind: domain-security
  name: foodnear.me Domain Security
  slug: foodnear-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: foodnear-me
tags:
- Food
- Restaurant
- Allergy-aware
- Miami
- Jacksonville
website: https://foodnear.me/
---
