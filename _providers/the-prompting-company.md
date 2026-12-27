---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 1
  name: The Prompting Company Agentic Access
  operation_count: 123
  slug: the-prompting-company-agentic-access
  summary_line: 123 operations · 73 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: 'Remote MCP server that lets ChatGPT, Claude and other OAuth-capable MCP clients work a TPC workspace: organizations, billing checkout, products, domains, analytics, prompts, topics, views, tracked URL'
  name: The Prompting Company MCP Server
  slug: tpc-mcp
- description: 'Free, sign-in-free remote MCP server that returns measured results on whether AI coding agents can integrate a developer API, SDK or tool from its documentation, with search, cards, weekly trends and '
  name: TPC Benchmarks MCP Server
  slug: tpc-benchmarks-mcp
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Account API from The Prompting Company, for account.
  name: The Prompting Company Account API
  slug: the-prompting-company-account-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Apps & Publishing API from The Prompting Company, for apps & publishing.
  name: The Prompting Company Apps & Publishing API
  slug: the-prompting-company-apps-publishing-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Content API from The Prompting Company, for content.
  name: The Prompting Company Content API
  slug: the-prompting-company-content-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Knowledge API from The Prompting Company, for knowledge.
  name: The Prompting Company Knowledge API
  slug: the-prompting-company-knowledge-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Personal agents API from The Prompting Company, for personal agents.
  name: The Prompting Company Personal agents API
  slug: the-prompting-company-personal-agents-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Personas API from The Prompting Company, for personas.
  name: The Prompting Company Personas API
  slug: the-prompting-company-personas-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Products API from The Prompting Company, for products.
  name: The Prompting Company Products API
  slug: the-prompting-company-products-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Prompts API from The Prompting Company, for prompts.
  name: The Prompting Company Prompts API
  slug: the-prompting-company-prompts-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Service Status API from The Prompting Company, for service status.
  name: The Prompting Company Service Status API
  slug: the-prompting-company-service-status-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Simulations API from The Prompting Company, for simulations.
  name: The Prompting Company Simulations API
  slug: the-prompting-company-simulations-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Traffic & Sources API from The Prompting Company, for traffic & sources.
  name: The Prompting Company Traffic & Sources API
  slug: the-prompting-company-traffic-sources-api
- baseURL: https://app.promptingco.com
  baseurl_source: declared
  description: The Visibility & Mentions API from The Prompting Company, for visibility & mentions.
  name: The Prompting Company Visibility & Mentions API
  slug: the-prompting-company-visibility-mentions-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/the-prompting-company/agentic-access/the-prompting-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-prompting-company-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-prompting-company/rate-limits/the-prompting-company-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-prompting-company-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-prompting-company/plans/the-prompting-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-prompting-company-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/rules/the-prompting-company-rules.yml
  title: ''
  type: Spectral
  url: rules/the-prompting-company-rules.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/vocabulary/the-prompting-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-prompting-company-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/the-prompting-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/the-prompting-company/cli/the-prompting-company-cli.yml
  title: ''
  type: CLI
  url: cli/the-prompting-company-cli.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/conventions/the-prompting-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-prompting-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/conventions/the-prompting-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-prompting-company-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.promptingcompany.com
- group: auth
  href: https://artifacts.apis.io/the-prompting-company/security/the-prompting-company-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/the-prompting-company-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/the-prompting-company/scopes/the-prompting-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-prompting-company-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.promptingcompany.com/mcp/connect
- group: operate
  title: ''
  type: StatusPage
  url: https://status.promptingcompany.com
- group: design
  href: https://artifacts.apis.io/the-prompting-company/lifecycle/the-prompting-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-prompting-company-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/errors/the-prompting-company-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-prompting-company-error-codes.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/errors/the-prompting-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-prompting-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-prompting-company/conformance/the-prompting-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-prompting-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-prompting-company/llms/the-prompting-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-prompting-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-prompting-company/a2a/the-prompting-company-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the-prompting-company-a2a.yml
- group: build
  href: https://artifacts.apis.io/the-prompting-company/mcp/the-prompting-company-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/the-prompting-company-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-prompting-company/mcp/the-prompting-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-prompting-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-prompting-company/well-known/the-prompting-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-prompting-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-prompting-company/hosts/the-prompting-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-prompting-company-hosts.yml
- group: build
  href: https://artifacts.apis.io/the-prompting-company/integrations/the-prompting-company-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-prompting-company-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/the-prompting-company/vendors/the-prompting-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-prompting-company-vendors.yml
- group: build
  href: https://artifacts.apis.io/the-prompting-company/packages/the-prompting-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-prompting-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-prompting-company/packages/the-prompting-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-prompting-company-packages.yml
- group: auth
  href: https://artifacts.apis.io/the-prompting-company/authentication/the-prompting-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-prompting-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-prompting-company/security/the-prompting-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-prompting-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptingcompany.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.promptingcompany.com/guides/quickstart-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.promptingcompany.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.promptingcompany.com/api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://promptingcompany.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/promptingcompany
- group: commercial
  title: ''
  type: Pricing
  url: https://promptingcompany.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.promptingco.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptingcompany.com/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptingcompany.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.promptingcompany.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://promptingcompany.com/privacy-policy
created: '2026-12-24'
description: The Prompting Company provides a platform that helps software products be discovered, recommended, and used by AI agents across AI Search, Coding Agents, and Personal Agents. It offers tools to find user questions, generate AI‑optimized content, map agent workflows, and improve agent experience for developers of APIs, CLIs, SDKs, and other infrastructure‑type products.
image: https://promptingcompany.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.promptingco.com over streamable HTTP requiring OAuth; 66 tools listed.
  name: The Prompting Company MCP
  slug: the-prompting-company-mcp
modified: '2026-12-24'
name: The Prompting Company
nav: Providers
network: true
overview: 'The Prompting Company publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Apps & Publishing API, Content API, and 11 more. Tagged areas include AI Search, Coding Agents, Personal Agents, Agent Experience, and Infrastructure.


  The The Prompting Company catalog on APIs.io includes 1 Spectral governance ruleset.


  The Prompting Company''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: The Prompting Company Plans Pricing
  plan_count: 4
  slug: the-prompting-company-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: The Prompting Company Rate Limits
  slug: the-prompting-company-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: The Prompting Company API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 7
  slug: the-prompting-company-rules
scopes:
- name: The Prompting Company Scopes
  scope_count: 12
  slug: the-prompting-company-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 65.1
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: The Prompting Company Authentication
  slug: the-prompting-company-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Prompting Company Domain Security
  slug: the-prompting-company-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: The Prompting Company Trust Center
  slug: the-prompting-company-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 9
skills:
- name: analyze-experiment
  slug: the-prompting-company-analyze-experiment
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-analyze-experiment.md
- name: exa-cao-metric
  slug: the-prompting-company-exa-cao-metric
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-exa-cao-metric.md
- name: generative-engine-optimization
  slug: the-prompting-company-generative-engine-optimization
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-generative-engine-optimization.md
- name: prompting-company
  slug: the-prompting-company-prompting-company
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-prompting-company.md
- name: the-prompting-company-setup-benchmark
  slug: the-prompting-company-setup-benchmark
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-setup-benchmark.md
- name: setup-experiment
  slug: the-prompting-company-setup-experiment
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-setup-experiment.md
- name: signal-config
  slug: the-prompting-company-signal-config
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-signal-config.md
- name: improve-agent-visibility
  slug: the-prompting-company-site-SKILL
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-site-SKILL.md
- name: skills-admin
  slug: the-prompting-company-skills-admin
  url: https://artifacts.apis.io/the-prompting-company/skills/the-prompting-company-skills-admin.md
slug: the-prompting-company
tags:
- AI Search
- Coding Agents
- Personal Agents
- Agent Experience
- Infrastructure
- Generative Engine Optimization
- AI Visibility
- Content
- Analytics
- MCP
website: https://www.promptingcompany.com
---
