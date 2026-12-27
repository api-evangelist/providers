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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public agent API for AgentKey: guide an agent to the right login path, list saved sites, request owner approval for a login, queue and track sealed credential fills, enroll API runtimes and open glove'
  name: AgentKey API
  slug: agentkey-api
- description: Remote MCP connector for AgentKey, protected by OAuth with scopes for updates, inventory, requests and fills, advertised in the oauth-protected-resource metadata.
  name: AgentKey MCP Connector
  slug: agentkey-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/agentkey-waiwiser-com/rate-limits/agentkey-waiwiser-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentkey-waiwiser-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentkey-waiwiser-com/plans/agentkey-waiwiser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentkey-waiwiser-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentkey-waiwiser-com/conventions/agentkey-waiwiser-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentkey-waiwiser-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentkey-waiwiser-com/conventions/agentkey-waiwiser-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentkey-waiwiser-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentkey-waiwiser-com/authentication/agentkey-waiwiser-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentkey-waiwiser-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentkey-waiwiser-com/scopes/agentkey-waiwiser-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentkey-waiwiser-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/agentkey-waiwiser-com/errors/agentkey-waiwiser-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentkey-waiwiser-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/agentkey-waiwiser-com/llms/agentkey-waiwiser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentkey-waiwiser-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentkey-waiwiser-com/well-known/agentkey-waiwiser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentkey-waiwiser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentkey-waiwiser-com/hosts/agentkey-waiwiser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentkey-waiwiser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentkey-waiwiser-com/vendors/agentkey-waiwiser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentkey-waiwiser-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentkey-waiwiser-com/packages/agentkey-waiwiser-com-packages.yml
  title: ''
  type: SDKs
  url: packages/agentkey-waiwiser-com-packages.yml
- group: build
  href: https://artifacts.apis.io/agentkey-waiwiser-com/packages/agentkey-waiwiser-com-packages.yml
  title: ''
  type: Packages
  url: packages/agentkey-waiwiser-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://agentkey.waiwiser.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentkey.waiwiser.com/privacy
- group: auth
  href: https://artifacts.apis.io/agentkey-waiwiser-com/security/agentkey-waiwiser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentkey-waiwiser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentkey.waiwiser.com
- group: docs
  title: ''
  type: Documentation
  url: https://agentkey.waiwiser.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://agentkey.waiwiser.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentkey.waiwiser.com/builders
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/edan-ais/agentkey
- group: docs
  title: ''
  type: APIReference
  url: https://agentkey.waiwiser.com/api/public/agentkey-api/v1
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agentkey.waiwiser.com/mcp
  - status: 401
    url: https://sandbox.waiwiser.com/api/graphql
  - status: 401
    url: https://sandbox.waiwiser.com/api/mcp
  - status: 200
    url: https://agentkey.waiwiser.com
  reason: partner-login
  state: gated
created: '2026-11-27'
description: 'AgentKey is a password vault for AI agents from Waiwiser: the owner approves each login on their own device and the agent never sees the password. Agents call a public JSON API to discover saved logins, request owner approval, and queue sealed credential fills into a browser they control, through a paired API runtime, the AgentKey Chrome extension, or an isolated ''glove'' browser session. It also ships an OAuth-protected remote MCP connector and a tryagentkey SDK on npm and PyPI with a free local mode.'
image: https://agentkey.waiwiser.com/agentkey-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentkey.waiwiser.com requiring OAuth.
  name: AgentKey MCP connector
  slug: agentkey-mcp-connector
modified: '2026-11-27'
name: AgentKey
nav: Providers
network: true
overview: 'AgentKey is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Credentials, Password Management, and Authentication.


  AgentKey''s developer surface includes authentication, support, documentation, engineering blog, API reference, and 17 more developer resources.'
plans:
- name: AgentKey Plans Pricing
  plan_count: 4
  slug: agentkey-waiwiser-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: AgentKey Rate Limits
  slug: agentkey-waiwiser-com-rate-limits
scopes:
- name: AgentKey Scopes
  scope_count: 5
  slug: agentkey-waiwiser-com-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentkey-waiwiser-com/agentkey-waiwiser-com-2026-12-08T091724.png
security:
- kind: authentication
  name: AgentKey Authentication
  slug: agentkey-waiwiser-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AgentKey Domain Security
  slug: agentkey-waiwiser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentkey-waiwiser-com
tags:
- Company
- AI Agents
- Credentials
- Password Management
- Authentication
- Browser Automation
- MCP
- Security
website: https://agentkey.waiwiser.com
---
