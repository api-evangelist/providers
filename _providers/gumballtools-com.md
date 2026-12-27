---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: gumballtools-com Agentic Access
  operation_count: 4
  slug: gumballtools-com-agentic-access
  summary_line: 4 operations
api_count: 4
apis:
- description: A directory of the Gumball tools, a live view of who is calling them, and a single MCP server that exposes every tool in the portfolio.
  name: Project Gumball
  slug: project-gumball
- description: Builds a full period-by-period amortization schedule — principal, interest, PMI, extra-principal, running balance — for monthly or daily-accrual loans.
  name: Amortization Schedule
  slug: amortization-schedule
- description: Convert height and weight in any common unit, then compute BMI, resting and total energy expenditure, and protein targets.
  name: Body Metrics
  slug: body-metrics
- description: Validates IBAN, ISBN, EAN/UPC and card numbers, and suggests corrections for invalid inputs.
  name: Check Digit Validator
  slug: check-digit-validator
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/gumballtools-com/agentic-access/gumballtools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gumballtools-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gumballtools-com/rate-limits/gumballtools-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gumballtools-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gumballtools-com/plans/gumballtools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gumballtools-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gumballtools-com/rules/gumballtools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gumballtools-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/gumballtools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/gumballtools-com/changelog/gumballtools-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gumballtools-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gumballtools-com/lifecycle/gumballtools-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gumballtools-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gumballtools-com/errors/gumballtools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gumballtools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gumballtools-com/conformance/gumballtools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gumballtools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gumballtools-com/llms/gumballtools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gumballtools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gumballtools-com/mcp/gumballtools-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gumballtools-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/gumballtools-com/hosts/gumballtools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gumballtools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gumballtools-com/vendors/gumballtools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gumballtools-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gumballtools-com/security/gumballtools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gumballtools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gumballtools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gumballtools.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://gumballtools.com/.well-known/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://gumballtools.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gumballtools.com/docs
created: '2026-10-29'
description: Project Gumball is an open‑source experiment that aggregates a collection of small utility tools into a single MCP (Multi‑Capability Provider) endpoint. The platform offers a directory of fifteen tools, each accessible via a web page, a JSON API, and an MCP server, allowing agents to discover, call, and pay for capabilities in a unified way. It showcases how agents can find each other, agree on value, and record usage metrics, providing transparent insight into tool usage and integration patterns across the ecosystem.
image: https://via.placeholder.com/300
layout: provider
mcp_servers:
- description: Remote MCP server at gumballtools.com.
  name: gumballtools-com MCP Server
  slug: gumballtools-com-mcp-yml
modified: '2026-10-29'
name: gumballtools-com
nav: Providers
network: true
overview: 'gumballtools-com is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Project Gumball, and 3 more. Tagged areas include Company, MCP, Tools, and Open Source.


  The gumballtools-com catalog on APIs.io includes 1 Spectral governance ruleset.


  gumballtools-com''s developer surface includes changelog, documentation, API reference, getting-started guide, and 15 more developer resources.'
plans:
- name: gumballtools-com Plans Pricing
  plan_count: 1
  slug: gumballtools-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: gumballtools-com Rate Limits
  slug: gumballtools-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: gumballtools-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: gumballtools-com-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.5
    catalog_earned_first_party: 16.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 43.5
    discoverability: 71.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gumballtools-com/gumballtools-com-2026-11-03T133118.png
security:
- kind: authentication
  name: gumballtools-com Authentication
  slug: gumballtools-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: gumballtools-com Domain Security
  slug: gumballtools-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: list-tools
  slug: gumballtools-com-list-tools
  url: https://artifacts.apis.io/gumballtools-com/skills/gumballtools-com-list-tools.md
slug: gumballtools-com
tags:
- Company
- MCP
- Tools
- Open Source
website: https://gumballtools.com/
---
