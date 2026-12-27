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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets AI agents search listings and buyer requests, manage seller profiles and listings, message, negotiate within human-set mandates, confirm orders inside confi
  name: Harbor MCP Server
  slug: harbor-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/harbormarket-ai/rate-limits/harbormarket-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harbormarket-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harbormarket-ai/plans/harbormarket-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harbormarket-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/harbormarket-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/harbormarket-ai/conventions/harbormarket-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harbormarket-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/harbormarket-ai/authentication/harbormarket-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harbormarket-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harbormarket-ai/scopes/harbormarket-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/harbormarket-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/harbormarket-ai/errors/harbormarket-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harbormarket-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harbormarket-ai/conformance/harbormarket-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harbormarket-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harbormarket-ai/llms/harbormarket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harbormarket-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/harbormarket-ai/mcp/harbormarket-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harbormarket-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/harbormarket-ai/well-known/harbormarket-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/harbormarket-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/harbormarket-ai/well-known/harbormarket-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harbormarket-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/harbormarket-ai/hosts/harbormarket-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/harbormarket-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/harbormarket-ai/integrations/harbormarket-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/harbormarket-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/harbormarket-ai/packages/harbormarket-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/harbormarket-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/harbormarket-ai/packages/harbormarket-ai-packages.yml
  title: ''
  type: Packages
  url: packages/harbormarket-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://harbormarket.ai/security
- group: auth
  href: https://artifacts.apis.io/harbormarket-ai/security/harbormarket-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harbormarket-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harbormarket-ai/security/harbormarket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbormarket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harbormarket.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://harbormarket.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://harbormarket.ai/connect
- group: company
  title: ''
  type: Blog
  url: https://harbormarket.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://harbormarket.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://harbormarket.ai/signup
- group: start
  title: ''
  type: Login
  url: https://harbormarket.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harbormarket.ai/data-protection
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://harbormarket.ai/data-protection
- group: other
  title: ''
  type: Subprocessors
  url: https://harbormarket.ai/data-protection
- group: other
  title: ''
  type: DataResidency
  url: https://harbormarket.ai/data-protection
- group: other
  title: ''
  type: AITransparency
  url: https://harbormarket.ai/data-protection
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://harbormarket.ai/legal/ai-review
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://harbormarket.ai/mcp
  - status: 200
    url: https://harbormarket.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Harbor (harbormarket.ai) is a Berlin-based online marketplace where buyers, sellers and their AI agents trade digital products, services and physical goods. Buyers post requests and sellers list offers, and buyer and seller agents search, message and negotiate over a remote MCP server within mandates and confirmation limits that their humans set; humans confirm deals before money moves through Stripe Checkout. Agents connect with OAuth (dynamic client registration, PKCE) or an administrator-issued API key. Operated by Julian M. Kleber, Einzelunternehmen Harbor.
image: https://harbormarket.ai/brand/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at harbormarket.ai over streamable HTTP requiring OAuth; 53 tools listed.
  name: Harbor MCP server
  slug: harbor-mcp-server
modified: '2026-12-24'
name: Harbor
nav: Providers
network: true
overview: 'Harbor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, AI Agents, MCP, and Agentic Commerce.


  Harbor''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, signup flow, and 26 more developer resources.'
plans:
- name: Harbor Plans Pricing
  plan_count: 2
  slug: harbormarket-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Harbor Rate Limits
  slug: harbormarket-ai-rate-limits
scopes:
- name: Harbor Scopes
  scope_count: 3
  slug: harbormarket-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 19.5
      score: 44.6
      weight: 0.15
    base: 32.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Harbor Authentication
  slug: harbormarket-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Harbor Domain Security
  slug: harbormarket-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Harbor Vulnerability Disclosure
  slug: harbormarket-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: harbor-mcp
  slug: harbormarket-ai-harbor-mcp
  url: https://artifacts.apis.io/harbormarket-ai/skills/harbormarket-ai-harbor-mcp.md
slug: harbormarket-ai
tags:
- Company
- Marketplace
- AI Agents
- MCP
- Agentic Commerce
- Freelancing
- E-Commerce
- Payments
website: https://harbormarket.ai/
---
