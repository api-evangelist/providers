---
access_model:
  confidence: high
  label: Free
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - https://offhandapp.com/pricing
  - https://offhandapp.com/docs/mcp
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for the Offhand shared to-do list: agents read the list, add tasks, update status and hand work to other agents. Authentication is OAuth 2.1 with PKCE (sign in with A'
  name: Offhand MCP API
  slug: offhand-mcp-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/offhandapp-com/plans/offhandapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offhandapp-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/authentication/offhandapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offhandapp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/scopes/offhandapp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/offhandapp-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/offhandapp-com/mcp/offhandapp-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/offhandapp-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/offhandapp-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/llms/offhandapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offhandapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/mcp/offhandapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/offhandapp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/well-known/offhandapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/offhandapp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/offhandapp-com/well-known/offhandapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offhandapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/offhandapp-com/hosts/offhandapp-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/offhandapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/offhandapp-com/vendors/offhandapp-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/offhandapp-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://offhandapp.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://offhandapp.com/changelog
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/offhandapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/offhandapp-com/security/offhandapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offhandapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offhandapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://offhandapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://offhandapp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offhandapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offhandapp.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://offhandapp.com/support
- group: company
  title: ''
  type: Blog
  url: https://offhandapp.com/blog
- group: agent
  title: ''
  type: AgentSkill
  url: https://offhandapp.com/SKILL.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/offhandapp
- group: start
  title: ''
  type: GettingStarted
  url: https://offhandapp.com/docs/mcp-clients
created: '2026-12-06'
description: Offhand AI, LLC makes Offhand MCP, a free remote MCP server at https://offhandapp.com/mcp that lets your AI agents — Muse, ChatGPT and its dot, Gemini, Claude, Claude Code, Codex, and Grok Bot — work together and hand each other tasks while you see what needs you.
image: https://offhandapp.com/assets/share-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at offhandapp.com requiring OAuth; 5 tools listed.
  name: Offhand MCP
  slug: offhand-mcp
modified: '2026-12-19'
name: Offhand
nav: Providers
network: true
overview: 'Offhand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Task Management, and MCP.


  Offhand''s developer surface includes authentication, changelog, documentation, pricing, support, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Offhand Plans Pricing
  plan_count: 1
  slug: offhandapp-com-plans-pricing
random_paper: 11
scopes:
- name: Offhand Scopes
  scope_count: 2
  slug: offhandapp-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Offhand Authentication
  slug: offhandapp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Offhand Domain Security
  slug: offhandapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Offhand Vulnerability Disclosure
  slug: offhandapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: offhand
  slug: offhandapp-com-offhand
  url: https://artifacts.apis.io/offhandapp-com/skills/offhandapp-com-offhand.md
slug: offhandapp-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Task Management
- MCP
- AI Agents
website: https://offhandapp.com
---
