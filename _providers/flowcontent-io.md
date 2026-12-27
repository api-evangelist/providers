---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FlowContent''s account API, exposed publicly as a remote Model Context Protocol server at https://api.flowcontent.io/api/mcp (listed in the official MCP Registry as io.flowcontent/mcp-server, with the '
  name: FlowContent API
  slug: flowcontent-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/flowcontent-io/conventions/flowcontent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowcontent-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flowcontent-io/security/flowcontent-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowcontent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowcontent-io/authentication/flowcontent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowcontent-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flowcontent-io/scopes/flowcontent-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flowcontent-io-scopes.yml
- group: other
  href: https://artifacts.apis.io/flowcontent-io/a2a/flowcontent-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flowcontent-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/flowcontent-io/well-known/flowcontent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowcontent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowcontent-io/hosts/flowcontent-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flowcontent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowcontent-io/integrations/flowcontent-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flowcontent-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flowcontent-io/vendors/flowcontent-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flowcontent-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowcontent-io/packages/flowcontent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flowcontent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flowcontent-io/packages/flowcontent-io-packages.yml
  title: ''
  type: Packages
  url: packages/flowcontent-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/flowcontent-io/security/flowcontent-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowcontent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowcontent-io/security/flowcontent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowcontent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowcontent.io/
- group: start
  title: ''
  type: Login
  url: https://www.flowcontent.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://www.flowcontent.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowcontent.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowcontent.io/privacy-policy
coverage:
  checked: '2026-12-25'
  detail: FlowContent's only API surface is a remote MCP server at api.flowcontent.io/api/mcp that answers 401 without an fc_ account token, its docs at flowcontent.io/docs redirect to the account login, and the /api/docs path the API root itself advertises returns 404, so no contract is published.
  evidence:
  - status: 401
    url: https://api.flowcontent.io/api/mcp
  - note: redirects to /auth/login?returnTo=/docs
    status: 200
    url: https://flowcontent.io/docs
  - note: JSON {"name":"FlowContent API","docs":"/api/docs"}
    status: 200
    url: https://api.flowcontent.io/
  - status: 404
    url: https://api.flowcontent.io/api/docs
  - status: 404
    url: https://api.flowcontent.io/openapi.json
  - status: 200
    url: https://api.flowcontent.io/.well-known/oauth-protected-resource
  reason: customer-only-docs
  state: gated
created: '2026-12-25'
description: FlowContent is a French marketing production platform that helps agencies, independents, creators and brands research markets, create websites, articles, images, videos and social content, prepare campaigns, deploy AI agents and track the resulting actions across channels such as LinkedIn, Instagram, TikTok, YouTube, Pinterest, Facebook and X. It is published by Flowblog (SIREN 993 014 307, RCS Lyon, Saint-Priest, France) and Devhighway LLC (Sherman Oaks, California), and lists a remote MCP server (io.flowcontent/mcp-server) in the official MCP Registry for connecting Claude, Cursor or other MCP clients to a FlowContent account.
image: https://www.flowcontent.io/og.png
layout: provider
mcp_servers:
- description: ''
  name: FlowContent MCP Server
  slug: mcp
modified: '2026-12-25'
name: FlowContent
nav: Providers
network: true
overview: 'FlowContent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Content Creation, Social Media, and AI Agents.


  FlowContent''s developer surface includes authentication, support, and 16 more developer resources.'
plans:
- name: FlowContent Plans Pricing
  plan_count: 0
  slug: flowcontent-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: FlowContent Rate Limits
  slug: flowcontent-io-rate-limits
scopes:
- name: FlowContent Scopes
  scope_count: 1
  slug: flowcontent-io-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FlowContent Authentication
  slug: flowcontent-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FlowContent Domain Security
  slug: flowcontent-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FlowContent Vulnerability Disclosure
  slug: flowcontent-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: flowcontent-io
tags:
- Company
- Marketing
- Content Creation
- Social Media
- AI Agents
- Video
- MCP
website: https://flowcontent.io/
---
