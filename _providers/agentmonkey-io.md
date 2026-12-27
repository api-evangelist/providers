---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, OAuth 2.1 sign-in) that relays an AI app''s tool calls to the Agentmonkey extension in the user''s browser: list open tabs, read a page outline or matching elements, '
  name: Agentmonkey MCP Server
  slug: agentmonkey-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/agentmonkey-io/plans/agentmonkey-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentmonkey-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentmonkey-io/conventions/agentmonkey-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentmonkey-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentmonkey-io/authentication/agentmonkey-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentmonkey-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentmonkey-io/scopes/agentmonkey-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentmonkey-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/agentmonkey-io/llms/agentmonkey-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentmonkey-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentmonkey-io/mcp/agentmonkey-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentmonkey-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentmonkey-io/well-known/agentmonkey-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentmonkey-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentmonkey-io/hosts/agentmonkey-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentmonkey-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentmonkey-io/integrations/agentmonkey-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentmonkey-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentmonkey-io/vendors/agentmonkey-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentmonkey-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentmonkey-io/packages/agentmonkey-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentmonkey-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentmonkey-io/packages/agentmonkey-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentmonkey-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentmonkey-io/security/agentmonkey-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentmonkey-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentmonkey.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentmonkey.io/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://agentmonkey.io/claude
- group: start
  title: ''
  type: Login
  url: https://agentmonkey.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentmonkey.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentmonkey.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentmonkey.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentmonkey.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agentmonkey.io/mcp
  - status: 200
    url: https://agentmonkey.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Agentmonkey is a browser extension for Chrome, Edge and Firefox paired with a remote MCP connector that lets a user''s own AI app (Claude, ChatGPT or another remote MCP client) customize any website: the AI reads the open page, writes CSS and JavaScript, and saves it as a "tweak" the browser applies on every visit. It is positioned as an AI-driven alternative to userscript and user-style managers such as Tampermonkey and Stylus, needs no API keys, and signs in over OAuth.'
image: https://agentmonkey.io/mascot.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentmonkey.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: Agentmonkey MCP server
  slug: agentmonkey-mcp-server
modified: '2026-12-24'
name: Agentmonkey
nav: Providers
network: true
overview: 'Agentmonkey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Browser Extension, Userscripts, and Artificial Intelligence.


  Agentmonkey''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Agentmonkey Plans Pricing
  plan_count: 1
  slug: agentmonkey-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Agentmonkey Rate Limits
  slug: agentmonkey-io-rate-limits
scopes:
- name: Agentmonkey Scopes
  scope_count: 3
  slug: agentmonkey-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 24.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agentmonkey Authentication
  slug: agentmonkey-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agentmonkey Domain Security
  slug: agentmonkey-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentmonkey-io
tags:
- Company
- MCP
- Browser Extension
- Userscripts
- Artificial Intelligence
- Web Customization
website: https://agentmonkey.io/
---
