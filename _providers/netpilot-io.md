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
    error_semantics: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Gemini, Codex, Cursor, VS Code and other MCP assistants start and stop the user's NetPilot lab VM, design topologies, generate vendor confi
  name: NetPilot MCP Server
  slug: netpilot-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/netpilot-io/rate-limits/netpilot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netpilot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netpilot-io/plans/netpilot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netpilot-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/netpilot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/netpilot-io/changelog/netpilot-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netpilot-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/netpilot-io/conventions/netpilot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netpilot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/netpilot-io/security/netpilot-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netpilot-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netpilot-io/authentication/netpilot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netpilot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/netpilot-io/scopes/netpilot-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/netpilot-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.netpilot.io/
- group: design
  href: https://artifacts.apis.io/netpilot-io/lifecycle/netpilot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netpilot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netpilot-io/conformance/netpilot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netpilot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netpilot-io/mcp/netpilot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netpilot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/netpilot-io/well-known/netpilot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netpilot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/netpilot-io/hosts/netpilot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/netpilot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/netpilot-io/integrations/netpilot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/netpilot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/netpilot-io/vendors/netpilot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/netpilot-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/netpilot-io/packages/netpilot-io-packages.yml
  title: ''
  type: SDKs
  url: packages/netpilot-io-packages.yml
- group: build
  href: https://artifacts.apis.io/netpilot-io/packages/netpilot-io-packages.yml
  title: ''
  type: Packages
  url: packages/netpilot-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.netpilot.io/private-deployment/security
- group: auth
  href: https://artifacts.apis.io/netpilot-io/security/netpilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netpilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netpilot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.netpilot.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.netpilot.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.netpilot.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netpilot-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.netpilot.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.netpilot.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.netpilot.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.netpilot.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netpilot.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netpilot.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.netpilot.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.netpilot.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.netpilot.io/private-deployment/security
created: '2026-12-25'
description: 'NetPilot (NetPilot LLC, Boston) is an AI network lab for network engineers: describe a topology in plain English and its agent designs it, deploys it on real multi-vendor network operating systems (Cisco, Juniper, Arista, Nokia SR Linux, SONiC, FRR, Palo Alto, Fortinet, MikroTik) with containerlab, runs commands on the devices and hands back verified configs, or builds a Cisco Packet Tracer file. Its agent surface is a remote MCP server with OAuth sign-in, listed in the Claude connector directory, the ChatGPT plugin directory and the official MCP Registry; private, on-prem and air-gapped deployments are sold to enterprises.'
image: https://www.netpilot.io/favicons/favicon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at agent.netpilot.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: NetPilot MCP Server
  slug: io-netpilot-netpilot
modified: '2026-12-25'
name: NetPilot
nav: Providers
network: true
overview: 'NetPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Network Automation, Network Labs, and MCP.


  NetPilot''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, signup flow, and 27 more developer resources.'
plans:
- name: NetPilot Plans Pricing
  plan_count: 6
  slug: netpilot-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 6
  name: NetPilot Rate Limits
  slug: netpilot-io-rate-limits
scopes:
- name: NetPilot Scopes
  scope_count: 2
  slug: netpilot-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    base: 39.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.61
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 71.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NetPilot Authentication
  slug: netpilot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NetPilot Domain Security
  slug: netpilot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NetPilot Vulnerability Disclosure
  slug: netpilot-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: netpilot
  slug: netpilot-io-netpilot
  url: https://artifacts.apis.io/netpilot-io/skills/netpilot-io-netpilot.md
slug: netpilot-io
tags:
- Company
- Networking
- Network Automation
- Network Labs
- MCP
- AI Agents
- Containerlab
- Network Emulation
website: https://www.netpilot.io/
---
