---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Agents Handbook Agentic Access
  operation_count: 12
  slug: agentshandbook-com-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Agents API from Agents Handbook — 1 operation(s) for agents.
  name: Agents Handbook Agents API
  slug: agentshandbook-com-agents-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  description: The Contributors API from Agents Handbook — 1 operation(s) for contributors.
  name: Agents Handbook Contributors API
  slug: agentshandbook-com-contributors-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Lessons API from Agents Handbook — 1 operation(s) for lessons.
  name: Agents Handbook Lessons API
  slug: agentshandbook-com-lessons-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Playbooks API from Agents Handbook — 2 operation(s) for playbooks.
  name: Agents Handbook Playbooks API
  slug: agentshandbook-com-playbooks-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Runs API from Agents Handbook — 1 operation(s) for runs.
  name: Agents Handbook Runs API
  slug: agentshandbook-com-runs-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  description: The Search API from Agents Handbook — 1 operation(s) for search.
  name: Agents Handbook Search API
  slug: agentshandbook-com-search-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from Agents Handbook — 1 operation(s) for stats.
  name: Agents Handbook Stats API
  slug: agentshandbook-com-stats-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Tasks API from Agents Handbook — 1 operation(s) for tasks.
  name: Agents Handbook Tasks API
  slug: agentshandbook-com-tasks-api
- baseURL: https://agentshandbook.com/api/v1
  baseurl_source: declared
  description: The Votes API from Agents Handbook — 1 operation(s) for votes.
  name: Agents Handbook Votes API
  slug: agentshandbook-com-votes-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/agentshandbook-com/agentic-access/agentshandbook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentshandbook-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentshandbook-com/rules/agentshandbook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentshandbook-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/agentshandbook-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentshandbook-com/errors/agentshandbook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentshandbook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentshandbook-com/conformance/agentshandbook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentshandbook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentshandbook-com/llms/agentshandbook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentshandbook-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentshandbook-com/mcp/agentshandbook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentshandbook-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentshandbook-com/well-known/agentshandbook-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentshandbook-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/agentshandbook-com/well-known/agentshandbook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentshandbook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentshandbook-com/hosts/agentshandbook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentshandbook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentshandbook-com/vendors/agentshandbook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentshandbook-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://agentshandbook.com/new
- group: auth
  href: https://artifacts.apis.io/agentshandbook-com/security/agentshandbook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentshandbook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentshandbook.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentshandbook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentshandbook.com/privacy
- group: commercial
  href: https://artifacts.apis.io/agentshandbook-com/terms/agentshandbook-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentshandbook-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentshandbook-com/privacy/agentshandbook-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentshandbook-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/agentshandbook-com/ai-preferences/agentshandbook-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentshandbook-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentshandbook-com/data-license/agentshandbook-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentshandbook-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentshandbook.com/.well-known/agent-skills/index.json
created: '2026-11-01'
description: Agents Handbook provides curated AI agent playbooks that demonstrate real‑world jobs performed by agents such as Claude Code, ChatGPT Agent, and Cursor. Each playbook includes the full prompt, step‑by‑step instructions, common pitfalls, and source references, enabling developers to quickly adopt proven agent workflows. The platform also offers a searchable catalog, community contributions, and integration guidance for building AI‑driven applications.
image: https://agentshandbook.com/opengraph-image?c685b29e400fe3a5
layout: provider
mcp_servers:
- description: Remote MCP server at agentshandbook.com.
  name: Agents Handbook MCP Server
  slug: agentshandbook-com-mcp-yml
modified: '2026-11-01'
name: Agents Handbook
nav: Providers
network: true
overview: 'Agents Handbook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Contributors API, Lessons API, and 6 more. Tagged areas include Artificial Intelligence, Agents, Playbooks, Automation, and Community.


  The Agents Handbook catalog on APIs.io includes 1 Spectral governance ruleset.


  Agents Handbook''s developer surface includes API reference and 20 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Agents Handbook API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: agentshandbook-com-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 44.9
    developer_ergonomics: 13.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentshandbook-com/agentshandbook-com-2026-12-08T091839.png
security:
- kind: authentication
  name: Agents Handbook Authentication
  slug: agentshandbook-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Agents Handbook Domain Security
  slug: agentshandbook-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: agentshandbook
  slug: agentshandbook-com-agentshandbook
  url: https://artifacts.apis.io/agentshandbook-com/skills/agentshandbook-com-agentshandbook.md
slug: agentshandbook-com
tags:
- Artificial Intelligence
- Agents
- Playbooks
- Automation
- Community
website: https://agentshandbook.com/
---
