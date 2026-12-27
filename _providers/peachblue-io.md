---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server that exposes a workspace's own synced Meta, TikTok, Google Ads and Amazon DSP performance data to MCP clients such as Claude Desktop and Claude Cod
  name: Peachblue MCP Server
  slug: peachblue-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/peachblue-io/rate-limits/peachblue-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peachblue-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peachblue-io/plans/peachblue-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peachblue-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peachblue-io/conventions/peachblue-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peachblue-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peachblue-io/authentication/peachblue-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peachblue-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/peachblue-io/conformance/peachblue-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peachblue-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peachblue-io/llms/peachblue-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peachblue-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/peachblue-io/mcp/peachblue-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peachblue-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peachblue-io/well-known/peachblue-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peachblue-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/peachblue-io/hosts/peachblue-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peachblue-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/peachblue-io/integrations/peachblue-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peachblue-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peachblue-io/vendors/peachblue-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peachblue-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peachblue-io/security/peachblue-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peachblue-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peachblue.io/
- group: docs
  title: ''
  type: Documentation
  url: https://peachblue.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://peachblue.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://peachblue.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://peachblue.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peachblue.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peachblue.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.peachblue.io/auth/signup?plan=pro&billing=monthly
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peachbluetech
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://peachblue.io/privacy
created: '2026-12-25'
description: Peachblue (Peachblue Technologies Inc., Ontario, Canada) is a creative intelligence platform for brands and agencies. It syncs ad creatives and daily performance from Meta, TikTok, Google Ads and Amazon DSP over OAuth, runs AI analysis on every image and video, scores creatives against campaign objectives, and offers Agent Peach, Brand Intel Reddit monitoring and Amazon DSP pacing and client reporting. Its developer surface is a remote, OAuth-protected, read-only MCP server that exposes the same tools Agent Peach uses to Claude and other MCP clients.
image: https://peachblue.io/opengraph-image?a1ae68de053610ae
layout: provider
mcp_servers:
- description: Remote MCP server at app.peachblue.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Peachblue MCP Server
  slug: io-peachblue-peachblue
modified: '2026-12-25'
name: Peachblue
nav: Providers
network: true
overview: 'Peachblue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Creative Analytics, Marketing, and MCP.


  Peachblue''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Peachblue Plans Pricing
  plan_count: 6
  slug: peachblue-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Peachblue Rate Limits
  slug: peachblue-io-rate-limits
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    base: 33.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Peachblue Authentication
  slug: peachblue-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peachblue Domain Security
  slug: peachblue-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peachblue-io
tags:
- Company
- Advertising
- Creative Analytics
- Marketing
- MCP
- Artificial Intelligence
- Ad Performance
website: https://peachblue.io/
---
