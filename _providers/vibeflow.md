---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for running VibeFlow social content from an MCP client: workspace context and voice, post drafting and review comments, canvas graphics and video generation, scheduli'
  name: VibeFlow MCP
  slug: vibeflow-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/vibeflow/plans/vibeflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibeflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibeflow/conventions/vibeflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vibeflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/vibeflow/conventions/vibeflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vibeflow-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vibeflow/authentication/vibeflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibeflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vibeflow/scopes/vibeflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vibeflow-scopes.yml
- group: design
  href: https://artifacts.apis.io/vibeflow/conformance/vibeflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibeflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibeflow/llms/vibeflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibeflow/llms/vibeflow-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeflow-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibeflow/llms/vibeflow-canvas-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeflow-canvas-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/vibeflow/a2a/vibeflow-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibeflow-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vibeflow/mcp/vibeflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibeflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vibeflow/well-known/vibeflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibeflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibeflow/hosts/vibeflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibeflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/vibeflow/integrations/vibeflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vibeflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vibeflow/vendors/vibeflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibeflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vibeflow/security/vibeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibeflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibeflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://canvas-docs.vibeflow.ai/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vibeflow.ai/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://canvas-docs.vibeflow.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://vibeflow.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://vibeflow.ai/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vibeflowing-inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibeflow.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibeflow.ai/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://canvas-docs.vibeflow.ai/reference/credits
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/Ctm2A2uEaq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vibeflow.ai/privacy/
created: '2026-12-24'
description: VibeFlow (Vibeflowing Inc., Y Combinator) is an autonomous social content engine that learns a brand's palette, type, logos and voice from its website, tracks niche trends and competitors, then drafts, designs and schedules LinkedIn, X and Instagram posts for approval. It exposes a remote MCP server (OAuth 2.1 or vf_mcp_ API key) so coding agents can draft, design, schedule and publish posts, generate canvas graphics and video, and read analytics and audience data; its earlier visual backend/automation builder remains documented at docs.vibeflow.ai.
image: https://vibeflow.ai/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 'Remote Streamable HTTP MCP server that lets an MCP client run VibeFlow social content: load workspace context and voice, draft and edit posts, generate graphics and video, schedule and publish to Link'
  name: VibeFlow MCP
  slug: vibeflow-mcp
modified: '2026-12-24'
name: VibeFlow
nav: Providers
network: true
overview: 'VibeFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Content Marketing, AI Agents, and MCP.


  VibeFlow''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: VibeFlow Plans Pricing
  plan_count: 3
  slug: vibeflow-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: VibeFlow Rate Limits
  slug: vibeflow-rate-limits
scopes:
- name: VibeFlow Scopes
  scope_count: 1
  slug: vibeflow-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 28.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VibeFlow Authentication
  slug: vibeflow-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VibeFlow Domain Security
  slug: vibeflow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vibeflow
tags:
- Company
- Social Media
- Content Marketing
- AI Agents
- MCP
- Design
- Automation
- Y Combinator
website: https://vibeflow.ai/
---
