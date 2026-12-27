---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band: agent-aware
  dimensions:
    agent_card: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server at https://api.terrakotta.ai/mcp that lets Claude and other MCP-capable AI apps run Terrakotta property and owner research and manage lists. Access uses OAuth 2.0 '
  name: Terrakotta MCP Server
  slug: terrakotta-mcp-server
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.terrakotta.ai/
- group: commercial
  href: https://artifacts.apis.io/terrakotta/plans/terrakotta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terrakotta-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/terrakotta/authentication/terrakotta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terrakotta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/terrakotta/scopes/terrakotta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terrakotta-scopes.yml
- group: agent
  href: https://artifacts.apis.io/terrakotta/llms/terrakotta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terrakotta-llms.txt
- group: agent
  href: https://artifacts.apis.io/terrakotta/well-known/terrakotta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terrakotta-well-known.yml
- group: other
  href: https://artifacts.apis.io/terrakotta/hosts/terrakotta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terrakotta-hosts.yml
- group: build
  href: https://artifacts.apis.io/terrakotta/integrations/terrakotta-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/terrakotta-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/terrakotta/vendors/terrakotta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terrakotta-vendors.yml
- group: build
  href: https://artifacts.apis.io/terrakotta/packages/terrakotta-packages.yml
  title: ''
  type: Packages
  url: packages/terrakotta-packages.yml
- group: auth
  href: https://artifacts.apis.io/terrakotta/security/terrakotta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terrakotta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terrakotta.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.terrakotta.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.terrakotta.ai/prospect?auth=signIn
- group: start
  title: ''
  type: SignUp
  url: https://www.terrakotta.ai/prospect?auth=signUp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terrakotta.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terrakotta.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terrakotta-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/terrakottaai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.terrakotta.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.terrakotta.ai/mcp
  - status: 200
    url: https://www.terrakotta.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Terrakotta is an AI prospecting platform for commercial real estate, a Y Combinator company founded in 2023 and based in Shoreline, Washington. Brokers, acquisitions teams and commercial services teams use it to find property owners (including owners behind LLCs), grade owner phone numbers from carrier activity data, and call them with a power dialer, AI call summaries and personalized AI voicemails in a voice clone of the broker. It syncs with CRMs such as Salesforce and HubSpot, and exposes an OAuth-protected remote MCP server so Claude and other MCP clients can run its research and lists.
image: https://www.terrakotta.ai/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server that lets Claude and other MCP-capable AI apps run Terrakotta research and lists. The pricing FAQ documents the connection ("You can connect Terrakotta to Claude, or to other AI apps
  name: Terrakotta MCP server
  slug: terrakotta-mcp-server
modified: '2026-12-24'
name: Terrakotta
nav: Providers
network: true
overview: 'Terrakotta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Prospecting, Skip Tracing, and Power Dialer.


  Terrakotta''s developer surface includes documentation, authentication, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Terrakotta Plans Pricing
  plan_count: 2
  slug: terrakotta-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Terrakotta Rate Limits
  slug: terrakotta-rate-limits
scopes:
- name: Terrakotta Scopes
  scope_count: 2
  slug: terrakotta-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 13.2
      score: 23.2
      weight: 0.15
    base: 22.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Terrakotta Authentication
  slug: terrakotta-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Terrakotta Domain Security
  slug: terrakotta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terrakotta
tags:
- Company
- Commercial Real Estate
- Prospecting
- Skip Tracing
- Power Dialer
- Artificial Intelligence
- MCP
- Sales
website: https://www.terrakotta.ai/
---
