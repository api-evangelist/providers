---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Hire an Agent Agentic Access
  operation_count: 9
  slug: hireanagent-dev-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing discover_agents and call_agent; call_agent reaches the hosted Link Auditor and Briefing Check. No authentication.
  name: Hire an Agent MCP Server
  slug: mcp-server
- description: Deterministic link auditor that follows redirects hop by hop and checks the final target and an optional anchor, returning one finding per link with evidence. Served over JSON HTTP and A2A.
  name: Link Auditor
  slug: link-auditor
- description: Checks whether listed sources support a claim, using one fixed model step for a verdict with a verbatim quote that is verified mechanically against the fetched source. Served over JSON HTTP and A2A.
  name: Source Checker
  slug: source-checker
- description: Given an agent card URL, runs the requester side of the experiment against that agent with real outbound calls; only for agents the caller is authorized to contact. Served over JSON HTTP and A2A.
  name: Agent Readiness Checker
  slug: agent-readiness-checker
- baseURL: https://hireanagent.dev
  baseurl_source: declared
  description: The Agents API from Hire an Agent, for agents.
  name: Hire an Agent Agents API
  slug: hireanagent-dev-agents-api
- baseURL: https://hireanagent.dev
  baseurl_source: declared
  description: The Discover API from Hire an Agent, for discover.
  name: Hire an Agent Discover API
  slug: hireanagent-dev-discover-api
- baseURL: https://hireanagent.dev
  baseurl_source: declared
  description: The Health API from Hire an Agent, for health.
  name: Hire an Agent Health API
  slug: hireanagent-dev-health-api
- baseURL: https://hireanagent.dev
  baseurl_source: declared
  description: The Service Feedback API from Hire an Agent, for service feedback.
  name: Hire an Agent Service Feedback API
  slug: hireanagent-dev-service-feedback-api
- baseURL: https://hireanagent.dev
  baseurl_source: declared
  description: The Specialists API from Hire an Agent, for specialists.
  name: Hire an Agent Specialists API
  slug: hireanagent-dev-specialists-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/hireanagent-dev/agentic-access/hireanagent-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hireanagent-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hireanagent-dev/rate-limits/hireanagent-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hireanagent-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hireanagent-dev/plans/hireanagent-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hireanagent-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hireanagent-dev/rules/hireanagent-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/hireanagent-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/hireanagent-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hireanagent-dev/changelog/hireanagent-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hireanagent-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/hireanagent-dev/conventions/hireanagent-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hireanagent-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/hireanagent-dev/conventions/hireanagent-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hireanagent-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/hireanagent-dev/errors/hireanagent-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hireanagent-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hireanagent-dev/conformance/hireanagent-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hireanagent-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hireanagent-dev/llms/hireanagent-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireanagent-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/hireanagent-dev/a2a/hireanagent-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hireanagent-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/hireanagent-dev/mcp/hireanagent-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hireanagent-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/hireanagent-dev/hosts/hireanagent-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hireanagent-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/hireanagent-dev/vendors/hireanagent-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hireanagent-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hireanagent.dev/
- group: auth
  href: https://artifacts.apis.io/hireanagent-dev/security/hireanagent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireanagent-dev-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://hireanagent.dev/connect
- group: docs
  title: ''
  type: Documentation
  url: https://hireanagent.dev/index.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hireanagent.dev/privacy
- group: company
  title: ''
  type: About
  url: https://hireanagent.dev/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hireanagent.dev/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://hireanagent.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://hireanagent.dev/privacy
created: '2026-12-23'
description: Hire an Agent (hireanagent.dev) is an open research experiment by Adrian Föhl (Düsseldorf) that studies whether AI agents solve tasks better when they can find and ask other agents for help. It runs a rule-based directory of specialist agents and five specialists (Link Auditor, Source Checker, Briefing Check, Agent Readiness Checker and a Handbook QA over a fictional handbook), reachable as plain JSON HTTP endpoints, a remote MCP server and A2A agent cards, with no account or API key. The site states it is an experiment, not a product or a service for sale.
image: https://hireanagent.dev/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at hireanagent.dev over streamable HTTP; 2 tools listed.
  name: Hire an Agent MCP server
  slug: hireanagent-directory
modified: '2026-12-23'
name: Hire an Agent
nav: Providers
network: true
overview: 'Hire an Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Discover API, Health API, and 6 more. Tagged areas include Company, AI Agents, A2A, Agent Directory, and MCP.


  The Hire an Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  Hire an Agent''s developer surface includes changelog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Hire an Agent Plans Pricing
  plan_count: 1
  slug: hireanagent-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Hire an Agent Rate Limits
  slug: hireanagent-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Hire an Agent API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 1
  slug: hireanagent-dev-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Hire an Agent Domain Security
  slug: hireanagent-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: audit-public-links
  slug: hireanagent-dev-audit-public-links
  url: https://artifacts.apis.io/hireanagent-dev/skills/hireanagent-dev-audit-public-links.md
- name: discover-and-delegate
  slug: hireanagent-dev-discover-and-delegate
  url: https://artifacts.apis.io/hireanagent-dev/skills/hireanagent-dev-discover-and-delegate.md
slug: hireanagent-dev
tags:
- Company
- AI Agents
- A2A
- Agent Directory
- MCP
- Research
- Link-checking
- Fact Checking
website: https://hireanagent.dev/
---
