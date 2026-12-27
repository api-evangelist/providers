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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets an AI assistant list MediaPilot workspaces and connected LinkedIn accounts, read posts, analytics, topics, comments and the credit bala
  name: MediaPilot MCP Server
  slug: mediapilot-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.media-pilot.io/
- group: commercial
  href: https://artifacts.apis.io/media-pilot-io/plans/media-pilot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/media-pilot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/media-pilot-io/conventions/media-pilot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/media-pilot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/media-pilot-io/authentication/media-pilot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/media-pilot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/media-pilot-io/scopes/media-pilot-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/media-pilot-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/media-pilot-io/conformance/media-pilot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/media-pilot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/media-pilot-io/llms/media-pilot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/media-pilot-io-llms.txt
- group: build
  href: https://artifacts.apis.io/media-pilot-io/mcp/media-pilot-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/media-pilot-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/media-pilot-io/mcp/media-pilot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/media-pilot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/media-pilot-io/well-known/media-pilot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/media-pilot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/media-pilot-io/hosts/media-pilot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/media-pilot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/media-pilot-io/integrations/media-pilot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/media-pilot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/media-pilot-io/vendors/media-pilot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/media-pilot-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.media-pilot.io/guides/connect-mediapilot-to-claude-mcp
- group: auth
  href: https://artifacts.apis.io/media-pilot-io/security/media-pilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/media-pilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.media-pilot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.media-pilot.io/guides
- group: company
  title: ''
  type: Blog
  url: https://www.media-pilot.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.media-pilot.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.media-pilot.io/register
- group: start
  title: ''
  type: Login
  url: https://www.media-pilot.io/login
- group: operate
  title: ''
  type: FAQ
  url: https://www.media-pilot.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.media-pilot.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.media-pilot.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.media-pilot.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.media-pilot.io/data-deletion
created: '2026-12-25'
description: MediaPilot is an AI tool for LinkedIn from GOBOX GmbH (Solothurn, Switzerland) that writes posts in a brand voice, generates images, schedules and publishes to LinkedIn profiles and company pages through the official LinkedIn API, reports post analytics and drafts replies to comments. It exposes its workspace to AI assistants such as Claude, ChatGPT, Cursor and VS Code through a remote Model Context Protocol server secured with OAuth 2.1, PKCE and dynamic client registration, with separate read, draft, schedule and publish permissions.
image: https://www.media-pilot.io/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.media-pilot.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: MediaPilot MCP server
  slug: io-media-pilot-mediapilot
modified: '2026-12-25'
name: MediaPilot
nav: Providers
network: true
overview: 'MediaPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LinkedIn, Social Media, Content Marketing, and Artificial Intelligence.


  MediaPilot''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, FAQ, and 19 more developer resources.'
plans:
- name: MediaPilot Plans Pricing
  plan_count: 3
  slug: media-pilot-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: MediaPilot Rate Limits
  slug: media-pilot-io-rate-limits
scopes:
- name: MediaPilot Scopes
  scope_count: 4
  slug: media-pilot-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MediaPilot Authentication
  slug: media-pilot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MediaPilot Domain Security
  slug: media-pilot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: media-pilot-io
tags:
- Company
- LinkedIn
- Social Media
- Content Marketing
- Artificial Intelligence
- MCP
- Scheduling
website: https://www.media-pilot.io/
---
