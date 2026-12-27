---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that gives an AI tool access to an Archipelago map: recall searches the map, remember keeps or corrects an item, forget retires one with a reason'
  name: Archipelago MCP Server
  slug: archipelago-mcp-server
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/archipelago-tools/cli/archipelago-tools-cli.yml
  title: ''
  type: CLI
  url: cli/archipelago-tools-cli.yml
- group: design
  href: https://artifacts.apis.io/archipelago-tools/conventions/archipelago-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archipelago-tools-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/AlexReiner98/archipelago/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/archipelago-tools/security/archipelago-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/archipelago-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/archipelago-tools/authentication/archipelago-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archipelago-tools-authentication.yml
- group: auth
  href: https://artifacts.apis.io/archipelago-tools/scopes/archipelago-tools-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archipelago-tools-scopes.yml
- group: build
  href: https://artifacts.apis.io/archipelago-tools/mcp/archipelago-tools-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/archipelago-tools-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/archipelago-tools/well-known/archipelago-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archipelago-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/archipelago-tools/hosts/archipelago-tools-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/archipelago-tools-hosts.yml
- group: build
  href: https://artifacts.apis.io/archipelago-tools/integrations/archipelago-tools-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/archipelago-tools-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/archipelago-tools/packages/archipelago-tools-packages.yml
  title: ''
  type: SDKs
  url: packages/archipelago-tools-packages.yml
- group: build
  href: https://artifacts.apis.io/archipelago-tools/packages/archipelago-tools-packages.yml
  title: ''
  type: Packages
  url: packages/archipelago-tools-packages.yml
- group: auth
  href: https://artifacts.apis.io/archipelago-tools/security/archipelago-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archipelago-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archipelago.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://app.archipelago.tools/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.archipelago.tools/docs/connecting
- group: operate
  title: ''
  type: Support
  url: https://app.archipelago.tools/docs/troubleshooting
- group: start
  title: ''
  type: SignUp
  url: https://app.archipelago.tools/signup
- group: start
  title: ''
  type: Login
  url: https://app.archipelago.tools/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlexReiner98
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AlexReiner98/archipelago
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archipelago.tools/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archipelago.tools/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://archipelago.tools/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://archipelago.tools/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://archipelago.tools/legal/privacy
created: '2026-12-24'
description: Archipelago is a hosted shared memory for teams and their AI agents, run by Aperture Design Tools Inc. (Toronto, Canada). A map keeps decisions and their reasons, conventions, facts and open work as a typed knowledge graph that people read in the browser and agents read and write through a remote MCP server at app.archipelago.tools/mcp (OAuth with dynamic client registration), using recall, remember, forget, do and plugins tools. Firms share one map; plugins are GitHub repositories that run in the map's plugin box, built with the MIT-licensed archipelago-sdk npm package.
image: https://archipelago.tools/emblem.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.archipelago.tools over streamable HTTP requiring OAuth; 7 tools listed.
  name: Archipelago MCP Server
  slug: archipelago-archipelago-tools
modified: '2026-12-24'
name: Archipelago
nav: Providers
network: true
overview: 'Archipelago is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agent Memory, and Knowledge Graph.


  Archipelago''s developer surface includes CLI, authentication, documentation, getting-started guide, support, signup flow, and 20 more developer resources.'
plans:
- name: Archipelago Plans Pricing
  plan_count: 0
  slug: archipelago-tools-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Archipelago Rate Limits
  slug: archipelago-tools-rate-limits
scopes:
- name: Archipelago Scopes
  scope_count: 1
  slug: archipelago-tools-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    base: 24.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 68.3
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Archipelago Authentication
  slug: archipelago-tools-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Archipelago Domain Security
  slug: archipelago-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Archipelago Vulnerability Disclosure
  slug: archipelago-tools-vulnerability-disclosure
  summary_line: contact published
slug: archipelago-tools
tags:
- Company
- MCP
- AI Agents
- Agent Memory
- Knowledge Graph
- Collaboration
- Developer Tools
website: https://archipelago.tools/
---
