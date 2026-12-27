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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Workflow86 public REST API for managing and running workflows, workflow sessions and components, tables and columns, tasks and forms, and AI workflow plans. Requests carry an organization API key '
  name: Workflow86 Public API
  slug: workflow86-public-api
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.workflow86.com/
- group: agent
  href: https://artifacts.apis.io/workflow86/mcp/workflow86-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workflow86-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/workflow86/plans/workflow86-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workflow86-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/workflow86/authentication/workflow86-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workflow86-authentication.yml
- group: design
  href: https://artifacts.apis.io/workflow86/lifecycle/workflow86-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workflow86-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/workflow86/hosts/workflow86-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workflow86-hosts.yml
- group: build
  href: https://artifacts.apis.io/workflow86/integrations/workflow86-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workflow86-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workflow86/vendors/workflow86-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workflow86-vendors.yml
- group: build
  href: https://artifacts.apis.io/workflow86/packages/workflow86-packages.yml
  title: ''
  type: SDKs
  url: packages/workflow86-packages.yml
- group: build
  href: https://artifacts.apis.io/workflow86/packages/workflow86-packages.yml
  title: ''
  type: Packages
  url: packages/workflow86-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://workflow86.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.workflow86.com/security
- group: auth
  href: https://artifacts.apis.io/workflow86/security/workflow86-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workflow86-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workflow86/security/workflow86-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workflow86-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workflow86.com
- group: company
  title: ''
  type: Blog
  url: https://www.workflow86.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workflow86.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workflow86.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.workflow86.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workflow86.com/terms-and-conditions-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workflow86oss
created: '2026-12-24'
description: Workflow86 (Workflow86 Inc.; Workflow86 Pty Ltd in its privacy policy) is a Y Combinator-backed platform for AI agents that run business processes lasting days or weeks — onboarding, reviews, approvals and the handoffs between them — with human approval gates, forms and tasks, tables, webhook triggers, HTTP requests and code steps. It exposes a public REST API at api.workflow86.com authenticated with an organization API key, and publishes an official local MCP server (@npm-workflow86/mcp-server) that lets agents list, run, publish and inspect workflows, sessions, tables, tasks and forms.
image: https://framerusercontent.com/assets/4JacECI4bGK3YKJyHiJY4PaBF8.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 22 tools listed.
  name: Workflow86 MCP Server
  slug: workflow86
modified: '2026-12-24'
name: Workflow86
nav: Providers
network: true
overview: 'Workflow86 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workflow Automation, AI Agents, Business Process Automation, and No-Code.


  Workflow86''s developer surface includes documentation, authentication, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Workflow86 Plans Pricing
  plan_count: 2
  slug: workflow86-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Workflow86 Rate Limits
  slug: workflow86-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 24.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 65.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Workflow86 Authentication
  slug: workflow86-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Workflow86 Domain Security
  slug: workflow86-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Workflow86 Vulnerability Disclosure
  slug: workflow86-vulnerability-disclosure
  summary_line: no policy recorded
slug: workflow86
tags:
- Company
- Workflow Automation
- AI Agents
- Business Process Automation
- No-Code
- Human-in-the-loop
- MCP
- Approvals
website: https://www.workflow86.com
---
