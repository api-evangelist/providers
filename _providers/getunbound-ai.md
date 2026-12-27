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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Unbound LLM Gateway gives developers one base URL and one key for every model their organization connects (Anthropic, OpenAI, Google, Amazon Bedrock, Google Vertex AI and their own OpenAI-compatib
  name: Unbound LLM Gateway API
  slug: llm-gateway
- description: Remote MCP server that lets Claude, ChatGPT, Claude Code or Codex ask about an organization's AI usage, cost, agent activity and policies. Served at https://mcp.getunbound.ai/mcp behind OAuth (anonymo
  name: Unbound MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/getunbound-ai/plans/getunbound-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getunbound-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getunbound-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/getunbound-ai/cli/getunbound-ai-cli.yml
  title: ''
  type: CLI
  url: cli/getunbound-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/getunbound-ai/conventions/getunbound-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getunbound-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getunbound-ai/authentication/getunbound-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getunbound-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getunbound-ai/scopes/getunbound-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getunbound-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/getunbound-ai/lifecycle/getunbound-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getunbound-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getunbound-ai/errors/getunbound-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getunbound-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getunbound-ai/conformance/getunbound-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getunbound-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getunbound-ai/llms/getunbound-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getunbound-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/getunbound-ai/a2a/getunbound-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getunbound-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/getunbound-ai/well-known/getunbound-ai-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getunbound-ai-gateway-security.txt
- group: agent
  href: https://artifacts.apis.io/getunbound-ai/well-known/getunbound-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getunbound-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getunbound-ai/hosts/getunbound-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getunbound-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/getunbound-ai/integrations/getunbound-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getunbound-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getunbound-ai/vendors/getunbound-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getunbound-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/getunbound-ai/packages/getunbound-ai-packages.yml
  title: ''
  type: Packages
  url: packages/getunbound-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/getunbound-ai/security/getunbound-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getunbound-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getunbound.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getunbound.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getunbound.ai/playbook/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getunbound.ai/cli/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.getunbound.ai/solutions/developers
- group: operate
  title: ''
  type: Support
  url: https://docs.getunbound.ai/support/overview
- group: operate
  title: ''
  type: Contact
  url: https://www.getunbound.ai/contact
- group: company
  title: ''
  type: About
  url: https://www.getunbound.ai/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.getunbound.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://www.getunbound.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.getunbound.ai/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getunbound.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.getunbound.ai/risk-assessment
- group: operate
  title: ''
  type: StatusPage
  url: https://unbound.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.getunbound.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://www.getunbound.ai/solutions/security
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.getunbound.ai/vulnerability-disclosure
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getunbound.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getunbound.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/websentry-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unboundsec/
- group: other
  title: ''
  type: X
  url: https://x.com/getunboundai
created: '2026-12-16'
description: Unbound (Unbound Security, legal entity Web Sentry, Inc.) is a Y Combinator-backed AI governance and security platform for AI coding agents. Positioned as an Agent Access Security Broker, it discovers the coding agents in use across an engineering organization (Claude Code, Cursor, Roo Code and others), routes their traffic through a governed gateway with API keys, applies policy controls, tracks agent spend and usage, and gives security teams audit trails and observability. It ships a CLI and integrations such as the Anthropic Compliance API.
image: https://getunbound.ai/opengraph-image?v=2
layout: provider
mcp_servers:
- description: Unbound's own hosted, remote MCP server. Per its docs, it lets Claude, ChatGPT, Claude Code or Codex answer questions about an organization's AI usage and cost, agent activity (terminal commands and M
  name: Unbound MCP Server
  slug: unbound-mcp-server
modified: '2026-12-16'
name: Unbound
nav: Providers
network: true
overview: 'Unbound is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Governance, AI Security, AI Coding Agents, and AI Gateway.


  Unbound''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, support, FAQ, and 33 more developer resources.'
plans:
- name: Unbound Plans Pricing
  plan_count: 2
  slug: getunbound-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Unbound Rate Limits
  slug: getunbound-ai-rate-limits
scopes:
- name: Unbound Scopes
  scope_count: 4
  slug: getunbound-ai-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    base: 42.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.9
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Unbound Authentication
  slug: getunbound-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Unbound Domain Security
  slug: getunbound-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getunbound-ai
tags:
- Company
- AI Governance
- AI Security
- AI Coding Agents
- AI Gateway
- Policy Enforcement
- Observability
- CLI
website: https://www.getunbound.ai/
---
