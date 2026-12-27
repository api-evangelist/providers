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
  score: 6.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Cosmopolitan Company Agentic Access
  operation_count: 6
  slug: okcluxuryhomeplanner-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: API for the Cosmopolitan Company planning tool
  name: OKC Custom Home & Remodel Readiness Planner API
  slug: okc-custom-home-remodel-readiness-planner-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/agentic-access/okcluxuryhomeplanner-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/okcluxuryhomeplanner-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/rules/okcluxuryhomeplanner-com-rules.yml
  title: ''
  type: Spectral
  url: rules/okcluxuryhomeplanner-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/errors/okcluxuryhomeplanner-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/okcluxuryhomeplanner-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/conformance/okcluxuryhomeplanner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okcluxuryhomeplanner-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/mcp/okcluxuryhomeplanner-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/okcluxuryhomeplanner-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/mcp/okcluxuryhomeplanner-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okcluxuryhomeplanner-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/hosts/okcluxuryhomeplanner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okcluxuryhomeplanner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/vendors/okcluxuryhomeplanner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okcluxuryhomeplanner-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/okcluxuryhomeplanner-com/security/okcluxuryhomeplanner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okcluxuryhomeplanner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okcluxuryhomeplanner.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okcluxuryhomeplanner.com/privacy
- group: other
  title: ''
  type: Disclaimer
  url: https://okcluxuryhomeplanner.com/disclaimer
- group: operate
  title: ''
  type: Contact
  url: https://okcluxuryhomeplanner.com/contact
created: '2026-11-19'
description: Cosmopolitan Company creates fully custom, modern luxury homes through a concierge-level, customer‑first process. Based in the Oklahoma City metro, they provide an educational planning tool that helps prospective homeowners evaluate feasibility, budget, timeline, technology priorities, and site conditions before building or remodeling. The service offers a personalized readiness brief and emphasizes integrated smart‑home technology, resilience, and professional verification.
image: https://okcluxuryhomeplanner.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at okcluxuryhomeplanner.com.
  name: Cosmopolitan Company MCP Server
  slug: okcluxuryhomeplanner-com-mcp-yml
modified: '2026-11-19'
name: Cosmopolitan Company
nav: Providers
network: true
overview: 'Cosmopolitan Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Custom Homes, Home Planning, Smart Home, and Oklahoma Real Estate.


  The Cosmopolitan Company catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Cosmopolitan Company API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: okcluxuryhomeplanner-com-rules
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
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
  previous_composite: 9.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cosmopolitan Company Domain Security
  slug: okcluxuryhomeplanner-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: run-readiness-planner
  slug: okcluxuryhomeplanner-com-run-readiness-planner
  url: https://artifacts.apis.io/okcluxuryhomeplanner-com/skills/okcluxuryhomeplanner-com-run-readiness-planner.md
slug: okcluxuryhomeplanner-com
tags:
- Custom Homes
- Home Planning
- Smart Home
- Oklahoma Real Estate
website: https://okcluxuryhomeplanner.com/
---
