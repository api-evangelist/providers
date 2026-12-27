---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official hosted Model Context Protocol (MCP) server that acts as the task layer for AI agents. Exposes tools to add, get, update, complete, delete, move, assign, label, and search tasks and lists, plu
  name: Superlist MCP Server
  slug: superlist-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/superlist/security/superlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superlist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superlist.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.superlist.com/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://help.superlist.com/en/articles/658028-superlist-mcp-server
- group: operate
  title: ''
  type: Support
  url: https://help.superlist.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.superlist.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.superlist.com/updates
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.superlist.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superlist.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.superlist.com/
- group: start
  title: ''
  type: Login
  url: https://app.superlist.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superlist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superlist.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superlistapp
- group: agent
  href: https://artifacts.apis.io/superlist/mcp/superlist-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superlist-mcp.yml
- group: auth
  href: https://artifacts.apis.io/superlist/authentication/superlist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superlist-authentication.yml
- group: agent
  href: https://artifacts.apis.io/superlist/well-known/superlist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superlist-well-known.yml
- group: design
  href: https://artifacts.apis.io/superlist/conformance/superlist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superlist-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superlist/llms/superlist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superlist-llms.txt
- group: design
  href: https://artifacts.apis.io/superlist/lifecycle/superlist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superlist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/superlist/conventions/superlist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superlist-conventions.yml
- group: design
  href: https://artifacts.apis.io/superlist/errors/superlist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superlist-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/superlist/changelog/superlist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superlist-changelog.yml
- group: agent
  href: https://artifacts.apis.io/superlist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/superlist/terms/superlist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superlist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superlist/privacy/superlist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superlist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superlist/eligibility/superlist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superlist-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superlistapp/superlist-assist
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superlistapp/superlist-assist-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superlistapp/superlist-mcp
created: '2026-07-17'
description: Superlist is an AI-powered task and list management application from the team behind Wunderlist, combining to-dos, notes, and lightweight project planning in a single collaborative workspace across Mac, Web, iOS, and Android. Its primary programmatic surface is an official hosted Model Context Protocol (MCP) server that lets Claude, ChatGPT, Cursor, and any MCP-compatible agent read and manage tasks, lists, labels, and views over natural language. The MCP endpoint is secured with a standards-based OAuth 2.0 authorization server (PKCE, dynamic client registration, RFC 8414 / RFC 9728 discovery). Superlist does not publish a traditional public REST API or OpenAPI; the MCP server is the agent-native integration layer.
image: https://framerusercontent.com/assets/xlouachsGTVuJaHXsYmxxI66e2s.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.superlist.com over HTTP; 22 tools listed.
  name: Superlist MCP Server
  slug: superlist
modified: '2026-07-21'
name: Superlist
nav: Providers
network: true
overview: 'Superlist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management Sector, Task Management, Productivity, and To-Do Lists.


  Superlist''s developer surface includes documentation, support, engineering blog, changelog, pricing, signup flow, authentication, and 23 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 17.9
      score: 22.0
      weight: 0.15
    base: 29.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 30.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superlist/superlist-2026-09-02T161240.png
security:
- kind: authentication
  name: Superlist Authentication
  slug: superlist-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Superlist Domain Security
  slug: superlist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Capture and organize tasks into lists
  slug: superlist-capture-and-organize
  url: https://artifacts.apis.io/superlist/skills/superlist-capture-and-organize.md
- name: Connect an agent to Superlist over MCP
  slug: superlist-connect-and-authenticate
  url: https://artifacts.apis.io/superlist/skills/superlist-connect-and-authenticate.md
- name: Run a daily planning review
  slug: superlist-daily-planning
  url: https://artifacts.apis.io/superlist/skills/superlist-daily-planning.md
slug: superlist
tags:
- Company
- Project Management Sector
- Task Management
- Productivity
- To-Do Lists
- Collaboration
- MCP
- Agents
- AI Assistant
website: https://superlist.com
---
