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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Build to Launch Agentic Access
  operation_count: 2
  slug: buildtolaunch-ai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Machine Control Protocol providing AI tools and prompt resources.
  name: Build to Launch MCP
  slug: build-to-launch-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/buildtolaunch-ai/agentic-access/buildtolaunch-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buildtolaunch-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/buildtolaunch-ai/rules/buildtolaunch-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/buildtolaunch-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/buildtolaunch-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/buildtolaunch-ai/errors/buildtolaunch-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buildtolaunch-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buildtolaunch-ai/conformance/buildtolaunch-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildtolaunch-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buildtolaunch-ai/llms/buildtolaunch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildtolaunch-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/buildtolaunch-ai/well-known/buildtolaunch-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildtolaunch-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/buildtolaunch-ai/hosts/buildtolaunch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildtolaunch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildtolaunch-ai/vendors/buildtolaunch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildtolaunch-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://community.buildtolaunch.ai/login
- group: auth
  href: https://artifacts.apis.io/buildtolaunch-ai/authentication/buildtolaunch-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildtolaunch-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/buildtolaunch-ai/security/buildtolaunch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildtolaunch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp.buildtolaunch.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mcp.buildtolaunch.ai/openapi.json
  - status: 401
    url: https://mcp.buildtolaunch.ai/mcp
  - status: 401
    url: https://mcp.buildtolaunch.ai/api/graphql
  - status: 200
    url: https://mcp.buildtolaunch.ai
  reason: partner-login
  state: gated
created: '2026-11-21'
description: Build to Launch provides an official MCP (Machine Control Protocol) for Claude, offering a library of over 470 methods, workflows, tools, and examples to help builders, writers, and business owners create AI‑driven applications. The platform includes guides, setups, and prompts across research, planning, automation, content creation, media generation, sales, maintenance, and more, plus a community and newsletter for ongoing support.
image: https://buildtolaunch.ai/profile-brand.jpg
layout: provider
modified: '2026-11-21'
name: Build to Launch
nav: Providers
network: true
overview: 'Build to Launch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Tools, Automation, and Community.


  The Build to Launch catalog on APIs.io includes 1 Spectral governance ruleset.


  Build to Launch''s developer surface includes authentication and 12 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Build to Launch API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: buildtolaunch-ai-rules
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Build to Launch Authentication
  slug: buildtolaunch-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Build to Launch Domain Security
  slug: buildtolaunch-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: buildtolaunch-ai-resource-usage
  slug: buildtolaunch-ai-resource-usage
  url: https://artifacts.apis.io/buildtolaunch-ai/skills/buildtolaunch-ai-resource-usage.md
slug: buildtolaunch-ai
tags:
- Artificial Intelligence
- Machine Learning
- Tools
- Automation
- Community
website: https://mcp.buildtolaunch.ai
---
