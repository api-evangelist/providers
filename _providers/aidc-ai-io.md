---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted Model Context Protocol server for the AIDC design engine (streamable HTTP). Agents size an AI data center, validate a design against electrical, cooling, layout and safety rules, and generate r
  name: AIDC Design Engine MCP Server
  slug: aidc-design-engine-mcp
- description: REST Agent API behind the AIDC design engine, used by the stdio MCP package for its design, validate and layout calls under /api/agent/. It requires a registered API key sent as a Bearer credential; t
  name: AIDC Agent API
  slug: aidc-agent-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Newsroom
  url: https://aidc-ai.io/media/home/rack-hall.html
- group: operate
  href: https://artifacts.apis.io/aidc-ai-io/rate-limits/aidc-ai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aidc-ai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aidc-ai-io/plans/aidc-ai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aidc-ai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aidc-ai-io/conventions/aidc-ai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aidc-ai-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://aidc-ai.io/terms
- group: auth
  href: https://artifacts.apis.io/aidc-ai-io/authentication/aidc-ai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aidc-ai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aidc-ai-io/scopes/aidc-ai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aidc-ai-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aidc-ai-io/lifecycle/aidc-ai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aidc-ai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aidc-ai-io/errors/aidc-ai-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aidc-ai-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aidc-ai-io/conformance/aidc-ai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aidc-ai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aidc-ai-io/llms/aidc-ai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidc-ai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aidc-ai-io/mcp/aidc-ai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aidc-ai-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aidc-ai-io/well-known/aidc-ai-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aidc-ai-io-security.txt
- group: agent
  href: https://artifacts.apis.io/aidc-ai-io/well-known/aidc-ai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidc-ai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aidc-ai-io/hosts/aidc-ai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aidc-ai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aidc-ai-io/integrations/aidc-ai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aidc-ai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aidc-ai-io/vendors/aidc-ai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aidc-ai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aidc-ai-io/packages/aidc-ai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aidc-ai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aidc-ai-io/packages/aidc-ai-io-packages.yml
  title: ''
  type: Packages
  url: packages/aidc-ai-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aidc-ai-io/security/aidc-ai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aidc-ai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aidc-ai-io/security/aidc-ai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidc-ai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidc-ai.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://aidc-ai.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aidc-ai.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aidc-ai.io/terms
- group: start
  title: ''
  type: Login
  url: https://aidc-ai.io/login?next=/
- group: operate
  title: ''
  type: Support
  url: https://aidc-ai.io/contact
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aidc-ai.io/api-keys
- group: start
  title: ''
  type: GettingStarted
  url: https://aidc-ai.io/#start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://aidc-ai.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aidc2026ai-melon
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aidc-ai.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://aidc-ai.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aidc-ai.io/api/mcp
  - status: 200
    url: https://aidc-ai.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AIDC (AIDC-AI.IO, 에이아이디씨) is a South Korean AI data center design software company whose engine helps project teams evaluate AI data center capacity, power, cooling and equipment layout for NVIDIA Hopper, Blackwell and Vera Rubin deployments, producing 3D planning views, equipment lists, CFD airflow screening and IFC4 reference models. It exposes its deterministic design engine to agents through a hosted MCP server (API-key or OAuth 2.1 sign-in), a first-party stdio MCP package on npm, and a REST Agent API that requires a registered API key, with a small free trial per member account.
image: https://aidc-ai.io/opengraph-image?f84a9a470879d87a
layout: provider
mcp_servers:
- description: Remote MCP server at aidc-ai.io over streamable HTTP requiring an API key; 3 tools listed.
  name: AIDC Design Engine MCP Server
  slug: aidc-design-engine-mcp-server
modified: '2026-12-24'
name: AIDC
nav: Providers
network: true
overview: 'AIDC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Data Centers, Data Center Design, Infrastructure, and MCP.


  AIDC''s developer surface includes authentication, pricing, support, getting-started guide, documentation, and 28 more developer resources.'
plans:
- name: AIDC Plans Pricing
  plan_count: 2
  slug: aidc-ai-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: AIDC Rate Limits
  slug: aidc-ai-io-rate-limits
scopes:
- name: AIDC Scopes
  scope_count: 1
  slug: aidc-ai-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 13.2
      score: 40.2
      weight: 0.15
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 86.7
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIDC Authentication
  slug: aidc-ai-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AIDC Domain Security
  slug: aidc-ai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AIDC Vulnerability Disclosure
  slug: aidc-ai-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aidc-ai-io
tags:
- Company
- AI Data Centers
- Data Center Design
- Infrastructure
- MCP
- Engineering
- Power and Cooling
- South Korea
website: https://aidc-ai.io/
---
