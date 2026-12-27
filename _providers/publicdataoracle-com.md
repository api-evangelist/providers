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
    agent_skills: false
    agentic_access: derived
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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Public Data Oracle Agentic Access
  operation_count: 8
  slug: publicdataoracle-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: Open-records API providing access to Mexico procurement data and US public records.
  name: Public Data Oracle API
  slug: public-data-oracle-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://publicdataoracle.com/blog/what-mexico-paaasop-actually-is
- group: agent
  href: https://artifacts.apis.io/publicdataoracle-com/agentic-access/publicdataoracle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publicdataoracle-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/publicdataoracle-com/plans/publicdataoracle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publicdataoracle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/publicdataoracle-com/rules/publicdataoracle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/publicdataoracle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/publicdataoracle-com/conformance/publicdataoracle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publicdataoracle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publicdataoracle-com/llms/publicdataoracle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publicdataoracle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/publicdataoracle-com/mcp/publicdataoracle-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/publicdataoracle-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/publicdataoracle-com/hosts/publicdataoracle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publicdataoracle-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/publicdataoracle-com/security/publicdataoracle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publicdataoracle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publicdataoracle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://publicdataoracle.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://publicdataoracle.com/signup
created: '2026-11-22'
description: Public Data Oracle provides commercial access to open records screening for U.S. assessment and right-of-way files, as well as Mexico's published annual procurement program. They offer free API keys with limited daily usage and paid plans for deeper access, emphasizing honest, non‑invented data from public sources. The service includes mineral, geothermal, helium, well water, and water‑rights checks, with transparent pricing and a focus on accurate public data.
layout: provider
mcp_servers:
- description: Remote MCP server at publicdataoracle.com.
  name: Public Data Oracle MCP Server
  slug: publicdataoracle-com-mcp-yml
modified: '2026-11-22'
name: Public Data Oracle
nav: Providers
network: true
overview: 'Public Data Oracle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Open Records, Geospatial, and Energy.


  The Public Data Oracle catalog on APIs.io includes 1 Spectral governance ruleset.


  Public Data Oracle''s developer surface includes engineering blog, pricing, signup flow, and 9 more developer resources.'
plans:
- name: Public Data Oracle Plans Pricing
  plan_count: 16
  slug: publicdataoracle-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Public Data Oracle API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: publicdataoracle-com-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 13.2
      score: 3.9
      weight: 0.15
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Public Data Oracle Domain Security
  slug: publicdataoracle-com-domain-security
  summary_line: TLSv1.3
slug: publicdataoracle-com
tags:
- Company
- Data
- Open Records
- Geospatial
- Energy
website: https://publicdataoracle.com/
---
