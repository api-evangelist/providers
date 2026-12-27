---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/virtue-ai/security/virtue-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtue-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.virtueai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.virtueai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.virtueai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.virtueai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Virtue-AI
- group: start
  title: ''
  type: SignUp
  url: https://www.virtueai.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtueai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtueai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/virtue-ai/security/virtue-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/virtue-ai-trust-center.yml
- group: other
  title: ''
  type: X
  url: https://x.com/VirtueAI_co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/virtue-ai/
- group: build
  href: https://artifacts.apis.io/virtue-ai/packages/virtue-ai-packages.yml
  title: ''
  type: Packages
  url: packages/virtue-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/virtue-ai/packages/virtue-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/virtue-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/virtue-ai/cli/virtue-ai-cli.yml
  title: ''
  type: CLI
  url: cli/virtue-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/virtue-ai/mcp/virtue-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/virtue-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/virtue-ai/authentication/virtue-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virtue-ai-authentication.yml
created: '2026-07-17'
description: Virtue AI is an enterprise AI security and safety company that secures AI agents, models, and applications across an organization. Its platform pairs real-time guardrails (VirtueGuard) with automated red-teaming (VirtueRed) and an agent-security suite (AgentSuite-Blue and AgentSuite-Red) to detect and prevent AI-related risks such as prompt injection, unsafe tool use, data exfiltration, and unsanctioned agents and apps running across cloud and endpoints. Virtue AI also ships an MCP gateway that proxies Model Context Protocol tool calls through policy enforcement, an official CLI connector for wiring agent runtimes into that gateway, and a Python package for building on its guardrail and evaluation tooling. The company is backed by Lightspeed Venture Partners and maintains a public developer docs site, research and benchmark leaderboards, and a Vanta-hosted trust center.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virtue-ai.png
layout: provider
mcp_servers:
- description: 'Virtue AI operates an MCP (Model Context Protocol) gateway as a product: a policy-enforcing proxy that sits in front of MCP tool servers and brokers tools/call requests for connected agent runtimes. G'
  name: Virtue Ai MCP Server
  slug: virtue-ai-mcp-gateway
modified: '2026-07-21'
name: Virtue Ai
nav: Providers
network: true
overview: 'Virtue Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, AI Safety, LLM Guardrails, and AI Agents.


  Virtue Ai''s developer surface includes documentation, engineering blog, signup flow, CLI, authentication, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 14.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.3
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtue-ai/virtue-ai-2026-10-11T194436.png
security:
- kind: authentication
  name: Virtue Ai Authentication
  slug: virtue-ai-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Virtue Ai Domain Security
  slug: virtue-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Virtue Ai Trust Center
  slug: virtue-ai-trust-center
  summary_line: trust center published
slug: virtue-ai
tags:
- Company
- AI Security
- AI Safety
- LLM Guardrails
- AI Agents
- Red Teaming
- MCP
- Agent Security
- Compliance
website: https://www.virtueai.com/
---
