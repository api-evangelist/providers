---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server at https://mcp.samaya.ai/mcp that connects ChatGPT, Claude and other AI applications to Samaya''s expert financial research capabilities. Live and reachable: an anonymous tools'
  name: Samaya MCP Server
  slug: samaya-mcp-server
- description: Application GraphQL endpoint at https://api.samaya.ai/graphql/ serving the Samaya web app at app.samaya.ai. The API host root 302s to /graphql/, and an anonymous introspection POST returns HTTP 401 "U
  name: Samaya GraphQL API
  slug: samaya-graphql-api
- baseURL: https://api.samaya.ai
  baseurl_source: declared
  description: The Organizations API from Samaya AI — 1 operation(s) for organizations.
  name: Samaya AI Organizations API
  slug: samaya-ai-organizations-api
- baseURL: https://api.samaya.ai
  baseurl_source: declared
  description: The Teams API from Samaya AI — 2 operation(s) for teams.
  name: Samaya AI Teams API
  slug: samaya-ai-teams-api
- baseURL: https://api.samaya.ai
  baseurl_source: declared
  description: The Users API from Samaya AI — 1 operation(s) for users.
  name: Samaya AI Users API
  slug: samaya-ai-users-api
artifact_total: 14
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://samaya.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://samaya.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.samaya.ai/v1/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://samaya.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/samaya-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.samaya.ai/sign-in
- group: start
  title: ''
  type: Login
  url: https://app.samaya.ai/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samaya.ai/privacy/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@samaya.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.samaya.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.samaya.ai/
- group: auth
  href: https://artifacts.apis.io/samaya-ai/security/samaya-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/samaya-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.samaya.ai/
- group: agent
  href: https://artifacts.apis.io/samaya-ai/llms/samaya-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samaya-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/samaya-ai/mcp/samaya-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/samaya-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/samaya-ai/well-known/samaya-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samaya-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/samaya-ai/authentication/samaya-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samaya-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/samaya-ai/scopes/samaya-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/samaya-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/samaya-ai/conventions/samaya-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/samaya-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/samaya-ai/lifecycle/samaya-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/samaya-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/samaya-ai/conformance/samaya-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samaya-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/samaya-ai/errors/samaya-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samaya-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samaya-ai/data-model/samaya-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samaya-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/samaya-ai/security/samaya-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samaya-ai-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/samaya-ai/rate-limits/samaya-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samaya-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/samaya-ai/plans/samaya-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samaya-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/samaya-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/samaya-ai/overlays/samaya-ai-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/samaya-ai-public-api-overlay.yaml
- group: other
  title: ''
  type: Research
  url: https://samaya.ai/research
- group: other
  href: https://artifacts.apis.io/samaya-ai/privacy/samaya-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/samaya-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/samaya-ai/compliance/samaya-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/samaya-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/samaya-ai/samaya-finance-skills
created: '2026-08-26'
description: 'Samaya AI builds domain-trained "Expert AI Agents" for financial services — investment research, client advisory and deal diligence — deployed across 10,000+ seats at bulge-bracket banks including Morgan Stanley. The platform ingests filings, broker research and a firm''s own proprietary documents, reconciles figures across them, and cites every number it returns. Founded in 2022 by Maithra Raghu (formerly Google Brain) and Fabio Petroni, it raised a $43.5M Series A led by NEA with NVentures (NVIDIA), Databricks Ventures, Eric Schmidt and Yann LeCun participating. Its machine surface is agent-first: a live OAuth-protected remote MCP server at mcp.samaya.ai that connects ChatGPT, Claude and other AI applications to Samaya''s research capabilities, plus a small "Samaya Public API" for org/team/user provisioning and an authenticated GraphQL endpoint behind the app.'
image: https://cdn.prod.website-files.com/68d859e7b33c148e692a2d17/68e48e3a26edcad357d09fa9_open-graph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.samaya.ai over streamable HTTP requiring OAuth.
  name: Samaya MCP Server
  slug: samaya-mcp-server
modified: '2026-10-06'
name: Samaya AI
nav: Providers
network: true
overview: 'Samaya AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Organizations API, Teams API, Users API, and 2 more. Tagged areas include Artificial Intelligence, Financial Services, Investment Research, AI Agents, and MCP.


  The Samaya AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Samaya AI''s developer surface includes API reference, engineering blog, signup flow, support, authentication, and 27 more developer resources.'
plans:
- name: Samaya AI Plans Pricing
  plan_count: 0
  slug: samaya-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Samaya AI Rate Limits
  slug: samaya-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Samaya AI API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: samaya-ai-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.38
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 44.7
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 38.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/samaya-ai/samaya-ai-2026-10-11T125547.png
security:
- kind: authentication
  name: Samaya AI Authentication
  slug: samaya-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Samaya AI Domain Security
  slug: samaya-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Samaya AI Trust Center
  slug: samaya-ai-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: samaya-ai-audit-org-users
  slug: samaya-ai-audit-org-users
  url: https://artifacts.apis.io/samaya-ai/skills/samaya-ai-audit-org-users.md
- name: samaya-ai-provision-team-membership
  slug: samaya-ai-provision-team-membership
  url: https://artifacts.apis.io/samaya-ai/skills/samaya-ai-provision-team-membership.md
slug: samaya-ai
tags:
- Artificial Intelligence
- Financial Services
- Investment Research
- AI Agents
- MCP
- Agent-Native
- Capital Markets
- Enterprise Search
- Retrieval
- GraphQL
website: https://samaya.ai/
---
