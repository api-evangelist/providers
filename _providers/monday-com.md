---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Monday.com Agentic Access
  operation_count: 1
  slug: monday-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: An expressive GraphQL API to interact with monday.com workflows, boards, items, users, and updates - automate processes, power integrations, and more.
  name: Monday.com API
  slug: monday-com
- baseURL: https://api.monday.com/v2
  baseurl_source: declared
  description: The Monday.com Platform GraphQL API API from Monday.com — 1 operation(s) for monday.com platform graphql api.
  name: Monday.com Platform GraphQL API
  phrasing_intents:
  - id: graphql
    intent: Run a GraphQL query or mutation
    question: How do I fetch my boards and items with a GraphQL query?
  phrasing_ops: 1
  slug: monday-com-monday-com-platform-graphql-api-api
artifact_total: 32
asyncapis:
- description: AsyncAPI 2.6 description of the monday.com webhook surface. monday.com webhooks deliver real-time board, item, subitem, column, and update events to a consumer-controlled HTTPS endpoint via HTTP POST.
  name: monday.com Webhooks
  slug: monday-com-webhooks-asyncapi
collections:
- collection_type: open
  name: monday.com Platform GraphQL Monday.com Platform GraphQL API API
  slug: open-monday-com-monday-com-platform-graphql-api-api
- collection_type: open
  name: monday.com Platform GraphQL API
  slug: open-monday-com
common:
- group: commercial
  href: https://artifacts.apis.io/monday-com/plans/monday-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monday-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monday-com/rate-limits/monday-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monday-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monday-com/finops/monday-com-finops.yml
  title: ''
  type: FinOps
  url: finops/monday-com-finops.yml
- group: other
  href: https://artifacts.apis.io/monday-com/a2a/monday-com-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/monday-com-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://www.monday.com/
- group: agent
  href: https://artifacts.apis.io/monday-com/agentic-access/monday-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monday-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/monday-com/security/monday-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monday-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monday-com/security/monday-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monday-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/monday-com/authentication/monday-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monday-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monday-com/scopes/monday-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monday-com-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mondaycom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mondaydotcom
- group: build
  title: ''
  type: Integrations
  url: https://developer.monday.com/apps
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.monday.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://monday.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/monday-claude-cowork-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/agentic-monday
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/duckdb-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/gemini-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mondaycom/vibe
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.monday.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://monday.com/.well-known/agent-skills/index.json
created: '2025-02-17'
description: An expressive API to interact with your workflows, automate processes, power integrations, and more!
features:
- Free for up to 2 users with 3 boards
- Basic at $9/seat/mo with unlimited items and viewers
- Standard at $12/seat/mo with 250 automation/integration actions
- Pro at $19/seat/mo with 25K automation/integration actions
- Enterprise with 250K actions, multi-level permissions, AI bundle
- GraphQL API at api.monday.com/v2
- 'Complexity budget: 5M points/min per account'
- Default 5K requests/day (raise via support)
- 10 concurrent requests cap
- Webhooks for board, item, column changes
- OAuth 2.0 and API tokens
- monday Apps Framework for marketplace apps
- Files API with S3-backed uploads
- Custom column types via Apps
- monday Forms and monday WorkForms
- monday CRM, Dev, Service product variants
finops:
- has_sources: true
  method: generated
  name: Monday.com Finops
  primary_unit: ''
  service_category: Work Management
  slug: monday-com-finops
  template: false
graphqls:
- description: An expressive GraphQL API to interact with monday.com workflows, boards, items, users, and updates - automate processes, power integrations, and more.
  name: Monday.com GraphQL API
  slug: monday-com-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monday-com.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.monday.com over HTTP.
  name: Monday.com MCP Server
  slug: monday-com
modified: '2026-09-16'
name: Monday.com
nav: Providers
network: true
overview: 'Monday.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Platform GraphQL API, and 1 more. Tagged areas include Work Management, CRM, Automation, GraphQL, and Collaboration.


  The Monday.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Monday.com''s developer surface includes authentication, engineering blog, and 23 more developer resources.'
plans:
- name: Monday.com Plans Pricing
  plan_count: 5
  slug: monday-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Monday.com Rate Limits
  slug: monday-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Monday.com — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: monday-com-asyncapi-spectral-rules
scopes:
- name: Monday.com Scopes
  scope_count: 7
  slug: monday-com-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 61.2
    developer_ergonomics: 24.9
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monday-com/monday-com-2026-06-20T185722.png
security:
- kind: authentication
  name: Monday.com Authentication
  slug: monday-com-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Monday.com Domain Security
  slug: monday-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Monday.com Trust Center
  slug: monday-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: monday-com
tags:
- Work Management
- CRM
- Automation
- GraphQL
- Collaboration
- A2A
- Project Management
website: https://www.monday.com/
---
