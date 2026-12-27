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
    agent_skills: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Given an Australian postcode, the current hot water system and household facts, returns the stackable heat pump rebates with eligibility gates and sources, the net outlay, annual saving, payback perio
  name: Australian Heat Pump Hot Water Rebate & Payback
  slug: heat-pump-hot-water-payback
- description: Checks whether an Australian tow vehicle and caravan combination is compliant, marginal or illegal across braked tow rating, towball download, GVM and GCM, and names the binding limit, as JSON (GET /a
  name: Australian Towing Legality Check
  slug: towing-legality
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/sourcemill-ai/conventions/sourcemill-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sourcemill-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/sourcemill-ai/llms/sourcemill-ai-towing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcemill-ai-towing-llms.txt
- group: agent
  href: https://artifacts.apis.io/sourcemill-ai/llms/sourcemill-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcemill-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sourcemill-ai/mcp/sourcemill-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sourcemill-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/sourcemill-ai/hosts/sourcemill-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sourcemill-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcemill-ai/vendors/sourcemill-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sourcemill-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sourcemill-ai/security/sourcemill-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcemill-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heatpump.sourcemill.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://heatpump.sourcemill.ai/llms.txt
created: '2026-12-24'
description: Australian Heat Pump Hot Water Rebate & Payback is a reference calculator published by the operator of sourcemill.ai (MCP registry namespace ai.sourcemill) that answers whether switching from gas or electric hot water to a heat pump pays at a given Australian postcode. It returns the rebates actually stackable there (federal STCs, Victorian Energy Upgrades, Solar Victoria and other state schemes, each with its eligibility gates and source), the net-of-rebate outlay, the payback period and which term is carrying the decision. It is exposed as an unauthenticated JSON GET endpoint and as a remote streamable-HTTP MCP server; the same operator runs a sibling Australian towing legality checker on towing.sourcemill.ai.
examples:
- key_count: 27
  name: Australian Heat Pump Hot Water Rebate & Payback Heatpump Verdict 3000 Example
  slug: sourcemill-ai-heatpump-verdict-3000-example
layout: provider
mcp_servers:
- description: Remote MCP server at heatpump.sourcemill.ai; 1 tool listed.
  name: Australian Heat Pump Hot Water Rebate & Payback MCP server
  slug: australian-heat-pump-hot-water-rebate-payback-mcp-server
modified: '2026-12-24'
name: Australian Heat Pump Hot Water Rebate & Payback
nav: Providers
network: true
overview: 'Australian Heat Pump Hot Water Rebate & Payback is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Heat Pumps, Rebates, and Australia.


  Australian Heat Pump Hot Water Rebate & Payback''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Australian Heat Pump Hot Water Rebate & Payback Plans Pricing
  plan_count: 0
  slug: sourcemill-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Australian Heat Pump Hot Water Rebate & Payback Rate Limits
  slug: sourcemill-ai-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Australian Heat Pump Hot Water Rebate & Payback Domain Security
  slug: sourcemill-ai-domain-security
  summary_line: TLSv1.3
slug: sourcemill-ai
tags:
- Company
- Energy
- Heat Pumps
- Rebates
- Australia
- MCP
- Calculators
- Sustainability
website: https://heatpump.sourcemill.ai/
---
