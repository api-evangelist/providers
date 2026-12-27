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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 7.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Toolalize Agentic Access
  operation_count: 4
  slug: toolalize-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Free, no-auth, deterministic unit and currency conversion API. Provides endpoints for unit conversion, currency conversion, listing units and rates.
  name: Toolalize Conversion API
  slug: toolalize-conversion-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/toolalize-com/agentic-access/toolalize-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolalize-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/toolalize-com/rules/toolalize-com-rules.yml
  title: ''
  type: Spectral
  url: rules/toolalize-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/toolalize-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toolalize-com/errors/toolalize-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolalize-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolalize-com/conformance/toolalize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolalize-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolalize-com/llms/toolalize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolalize-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/toolalize-com/mcp/toolalize-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toolalize-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/toolalize-com/hosts/toolalize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolalize-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/toolalize-com/security/toolalize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolalize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolalize.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolalize.com/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolalize.com/en
created: '2026-11-26'
description: Toolalize provides a wide collection of online calculators and conversion tools covering health, finance, engineering, and everyday utilities. Users can instantly compute BMI, calorie needs, running pace, financial loan terms, unit conversions, and many other calculations without installing software. The platform emphasizes ease of use, accessibility, and a comprehensive set of utilities for personal and professional needs.
image: https://toolalize.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at toolalize.com.
  name: Toolalize MCP Server
  slug: toolalize-com-mcp-yml
modified: '2026-11-26'
name: Toolalize
nav: Providers
network: true
overview: 'Toolalize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calculator, Conversion, Health, Finance, and Engineering.


  The Toolalize catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Toolalize API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: toolalize-com-rules
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toolalize Domain Security
  slug: toolalize-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: toolalize-com
tags:
- Calculator
- Conversion
- Health
- Finance
- Engineering
- Utility
website: https://toolalize.com/
---
