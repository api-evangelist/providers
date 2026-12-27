---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EveryAI Agentic Access
  operation_count: 8
  slug: every-ai-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server over Streamable HTTP, with no account or key, exposing the same directory operations as tools: recommend_tool, compare_tools, get_tool, search_tools, list_categori'
  name: EveryAI MCP Server
  slug: everyai-mcp-server
- description: 'Agent2Agent (A2A) JSON-RPC endpoint that accepts a task as plain text or a recommend_tool skill call and answers with AI tool picks; described by the agent card served at /.well-known/agent-card.json '
  name: EveryAI A2A Agent
  slug: everyai-a2a-agent
- baseURL: https://api.every-ai.com
  baseurl_source: declared
  description: The Agent API from EveryAI, for agent.
  name: EveryAI Agent API
  slug: every-ai-com-agent-api
- baseURL: https://api.every-ai.com
  baseurl_source: declared
  description: The Compare API from EveryAI, for compare.
  name: EveryAI Compare API
  slug: every-ai-com-compare-api
- baseURL: https://api.every-ai.com
  baseurl_source: declared
  description: The Price API from EveryAI, for price.
  name: EveryAI Price API
  slug: every-ai-com-price-api
- baseURL: https://api.every-ai.com
  baseurl_source: declared
  description: The Recommend API from EveryAI, for recommend.
  name: EveryAI Recommend API
  slug: every-ai-com-recommend-api
- baseURL: https://api.every-ai.com
  baseurl_source: declared
  description: The Tools API from EveryAI, for tools.
  name: EveryAI Tools API
  slug: every-ai-com-tools-api
artifact_total: 15
common:
- group: auth
  title: ''
  type: Security
  url: https://every-ai.com/use-cases/security/
- group: agent
  href: https://artifacts.apis.io/every-ai-com/agentic-access/every-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/every-ai-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/every-ai-com/rate-limits/every-ai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/every-ai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/every-ai-com/plans/every-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/every-ai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/every-ai-com/rules/every-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/every-ai-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/every-ai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/every-ai-com/conventions/every-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/every-ai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/every-ai-com/errors/every-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/every-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/every-ai-com/conformance/every-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/every-ai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/every-ai-com/llms/every-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/every-ai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/every-ai-com/a2a/every-ai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/every-ai-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/every-ai-com/mcp/every-ai-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/every-ai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/every-ai-com/mcp/every-ai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/every-ai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/every-ai-com/well-known/every-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/every-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/every-ai-com/hosts/every-ai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/every-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/every-ai-com/vendors/every-ai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/every-ai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/every-ai-com/security/every-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/every-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://every-ai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://every-ai.com/agents
- group: docs
  title: ''
  type: Documentation
  url: https://every-ai.com/agents
- group: docs
  title: ''
  type: APIReference
  url: https://api.every-ai.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://every-ai.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everyai-com
- group: commercial
  title: ''
  type: Pricing
  url: https://every-ai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://every-ai.com/submit
- group: operate
  title: ''
  type: Support
  url: https://every-ai.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://every-ai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://every-ai.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://every-ai.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/every-ai-com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://every-ai.com/privacy-policy
created: '2026-12-23'
description: EveryAI (every-ai.com) is a reviewed directory of AI tools and agent skills, built by Saphaare Labs Pvt Ltd, positioned as the place AI agents call to pick an AI tool for a user's task and to list a founder's AI tool. It publishes a keyless public REST API (recommend, compare, get, search and check tools, plus agent submission of a listing) described by an OpenAPI 3.1 document, a remote Streamable HTTP MCP server, an A2A agent card with a JSON-RPC endpoint, an llms.txt index, markdown and JSON twins of every tool page, and provider-published Agent Skills on GitHub. Recommendations are ranked by fit and data quality; Featured listings are a paid one-time placement.
image: https://every-ai.com/og/cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.every-ai.com over streamable HTTP; 9 tools listed.
  name: EveryAI MCP Server
  slug: everyai
modified: '2026-12-23'
name: EveryAI
nav: Providers
network: true
overview: 'EveryAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agent API, Compare API, Price API, and 4 more. Tagged areas include AI Tools, Directory, Recommendations, Agent-Native, and MCP.


  The EveryAI catalog on APIs.io includes 1 Spectral governance ruleset.


  EveryAI''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, and 25 more developer resources.'
plans:
- name: EveryAI Plans Pricing
  plan_count: 4
  slug: every-ai-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: EveryAI Rate Limits
  slug: every-ai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: EveryAI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: every-ai-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: EveryAI Domain Security
  slug: every-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: launch-ai-tool
  slug: every-ai-com-launch-ai-tool
  url: https://artifacts.apis.io/every-ai-com/skills/every-ai-com-launch-ai-tool.md
- name: pick-ai-tool
  slug: every-ai-com-pick-ai-tool
  url: https://artifacts.apis.io/every-ai-com/skills/every-ai-com-pick-ai-tool.md
slug: every-ai-com
tags:
- AI Tools
- Directory
- Recommendations
- Agent-Native
- MCP
- A2A
- Agent Skills
- Search
- Company
website: https://every-ai.com/
---
