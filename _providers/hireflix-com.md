---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote Model Context Protocol server for Hireflix. AI tools sign in with a Hireflix account over OAuth (no API key) and can list and create positions, invite candidates, read interviews and r
  name: Hireflix MCP Server
  slug: hireflix-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/hireflix-com/plans/hireflix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hireflix-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hireflix-com/llms/hireflix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireflix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hireflix-com/a2a/hireflix-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hireflix-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/hireflix-com/mcp/hireflix-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hireflix-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hireflix-com/well-known/hireflix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hireflix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hireflix-com/hosts/hireflix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hireflix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hireflix-com/vendors/hireflix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hireflix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hireflix.com/terms-users
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hireflix.com/privacy-policy-users
- group: company
  title: ''
  type: Blog
  url: https://hireflix.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hireflix.com/tech/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hireflix
- group: auth
  href: https://artifacts.apis.io/hireflix-com/security/hireflix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hireflix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hireflix-com/security/hireflix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireflix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hireflix.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hireflix.com/ai/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hireflix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hireflix.com/pricing
- group: agent
  title: ''
  type: AgentSkill
  url: https://docs.hireflix.com/skill.md
created: '2026-12-17'
description: 'Hireflix is a one-way video interview platform: hiring teams create positions with recorded questions, invite candidates to record answers on their own time, then review, score, shortlist and share interviews. Hireflix runs an official remote MCP server at https://mcp.hireflix.com/mcp with OAuth sign-in, so Claude, ChatGPT, Gemini, Copilot Studio, Cursor or VS Code can manage positions, interviews and webhooks, and publishes an llms.txt index and an agent skill file.'
image: https://cdn.hireflix.com/webapp-website/815bd173f5/images/33ffc70b70b80a7ce217.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hireflix.com requiring OAuth; 21 tools listed.
  name: Hireflix MCP Server
  slug: hireflix-mcp-server
modified: '2026-12-17'
name: Hireflix
nav: Providers
network: true
overview: 'Hireflix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Interviews, Recruiting, Hiring, Human Resources, and MCP.


  Hireflix''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: Hireflix Plans Pricing
  plan_count: 3
  slug: hireflix-com-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 18.8
      score: 28.2
      weight: 0.15
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hireflix Domain Security
  slug: hireflix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hireflix Vulnerability Disclosure
  slug: hireflix-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: hireflix
  slug: hireflix-com-hireflix
  url: https://artifacts.apis.io/hireflix-com/skills/hireflix-com-hireflix.md
slug: hireflix-com
tags:
- Video Interviews
- Recruiting
- Hiring
- Human Resources
- MCP
- AI Agents
website: https://hireflix.com
---
