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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP, OAuth 2.1 with per-resource scopes) that exposes a user's own VoIP.ms account to AI assistants - phone numbers, messaging, voicemail, fax, call routing, port
  name: The (Unofficial) VoIP.ms MCP Server
  slug: voipms-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/ecliptical-io/rate-limits/ecliptical-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecliptical-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecliptical-io/plans/ecliptical-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecliptical-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ecliptical-io/cli/ecliptical-io-cli.yml
  title: ''
  type: CLI
  url: cli/ecliptical-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/ecliptical-io/authentication/ecliptical-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecliptical-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ecliptical-io/scopes/ecliptical-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ecliptical-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ecliptical-io/conformance/ecliptical-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecliptical-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecliptical-io/mcp/ecliptical-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecliptical-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecliptical-io/well-known/ecliptical-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecliptical-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecliptical-io/hosts/ecliptical-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ecliptical-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecliptical-io/integrations/ecliptical-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ecliptical-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ecliptical-io/vendors/ecliptical-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ecliptical-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ecliptical-io/packages/ecliptical-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ecliptical-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ecliptical-io/packages/ecliptical-io-packages.yml
  title: ''
  type: Packages
  url: packages/ecliptical-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ecliptical-io/security/ecliptical-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecliptical-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eclipticalsoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://voipms-mcp.ecliptical.io/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://voipms-mcp.ecliptical.io/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://voipms-mcp.ecliptical.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://voipms-mcp.ecliptical.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voipms-mcp.ecliptical.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voipms-mcp.ecliptical.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ecliptical
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/ecliptical
- group: other
  title: ''
  type: DataResidency
  url: https://voipms-mcp.ecliptical.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voipms-mcp.ecliptical.io/privacy
created: '2026-12-24'
description: Ecliptical Software Inc. is a software consultancy in Golden, British Columbia, Canada that builds with Rust, Kubernetes and cloud-native technology. It operates The (Unofficial) VoIP.ms MCP Server, a hosted remote Model Context Protocol server (and an installable local stdio binary) that lets AI assistants such as Claude, ChatGPT, Cursor and VS Code work with a VoIP.ms account - phone numbers (DIDs), SMS and MMS, voicemail, fax, call flow and IVR, queues, conferences, porting, E911, billing, call detail records and reseller clients - under fine-grained OAuth 2.1 per-resource read and write scopes. The service is independent and not affiliated with VoIP.ms. Ecliptical also publishes open-source Rust crates, including an async client for the VoIP.ms REST API.
image: https://www.eclipticalsoftware.com/ecliptical-md.png
layout: provider
mcp_servers:
- description: Remote MCP server at voipms-mcp.ecliptical.io over streamable HTTP requiring OAuth.
  name: Ecliptical Software MCP Server
  slug: io-ecliptical-voipms-mcp
modified: '2026-12-25'
name: Ecliptical Software
nav: Providers
network: true
overview: 'Ecliptical Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Telephony, VoIP, and SMS.


  Ecliptical Software''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, support, and 19 more developer resources.'
plans:
- name: Ecliptical Software Plans Pricing
  plan_count: 3
  slug: ecliptical-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Ecliptical Software Rate Limits
  slug: ecliptical-io-rate-limits
scopes:
- name: Ecliptical Software Scopes
  scope_count: 34
  slug: ecliptical-io-scopes
  summary_line: 34 scopes · authorization_code/refresh_token/urn:ietf:params:oauth:grant-type:device_code
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 20.4
      score: 31.3
      weight: 0.15
    base: 33.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 68.3
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ecliptical Software Authentication
  slug: ecliptical-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ecliptical Software Domain Security
  slug: ecliptical-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ecliptical-io
tags:
- Company
- MCP
- Telephony
- VoIP
- SMS
- Voicemail
- Rust
- OAuth
website: https://www.eclipticalsoftware.com/
---
