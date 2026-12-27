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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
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
- description: 'Remote Model Context Protocol server (streamable-http) published in the official MCP registry as io.hypeline/hypeline v1.0.0: "Give an AI agent eyes on the web: turn any feed, page, or stream into ded'
  name: Hypeline MCP Server
  slug: hypeline-mcp
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/hypeline-io/conventions/hypeline-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hypeline-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hypeline-io/conventions/hypeline-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hypeline-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hypeline-io/authentication/hypeline-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypeline-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hypeline-io/scopes/hypeline-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hypeline-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hypeline-io/lifecycle/hypeline-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hypeline-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hypeline-io/errors/hypeline-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypeline-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypeline-io/conformance/hypeline-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypeline-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hypeline-io/hosts/hypeline-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hypeline-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hypeline-io/integrations/hypeline-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hypeline-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hypeline-io/vendors/hypeline-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hypeline-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hypeline-io/packages/hypeline-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hypeline-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hypeline-io/packages/hypeline-io-packages.yml
  title: ''
  type: Packages
  url: packages/hypeline-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hypeline-io/security/hypeline-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypeline-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypeline.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hypeline-io
coverage:
  checked: '2026-12-25'
  detail: The only advertised surface is the MCP registry remote https://mcp.hypeline.io/mcp, whose host CNAMEs to a DigitalOcean app that returns NXDOMAIN, the registry-linked repo Hypeline-io/hypeline is 404, and hypeline.io itself is a wordmark page with no docs, llms.txt or contract.
  evidence:
  - status: 200
    url: https://hypeline.io/
  - status: 404
    url: https://hypeline.io/llms.txt
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=hypeline
  - status: dns-nxdomain
    url: https://mcp.hypeline.io/mcp
  - status: 404
    url: https://api.github.com/repos/Hypeline-io/hypeline
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: 'Hypeline gives AI agents eyes on the web: it turns any feed, web page or stream into deduplicated change events that an agent can act on, and publishes this as a remote Model Context Protocol (MCP) server listed in the official MCP registry as io.hypeline/hypeline. The company''s own site at hypeline.io is currently a minimal wordmark page with no public documentation, pricing or terms pages; its GitHub organization is Hypeline-io.'
image: https://hypeline.io/apple-touch-icon.png
layout: provider
modified: '2026-12-25'
name: Hypeline
nav: Providers
network: true
overview: 'Hypeline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Web Monitoring, and Change Detection.


  Hypeline''s developer surface includes authentication and 14 more developer resources.'
plans:
- name: Hypeline Plans Pricing
  plan_count: 0
  slug: hypeline-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Hypeline Rate Limits
  slug: hypeline-io-rate-limits
scopes:
- name: Hypeline Scopes
  scope_count: 7
  slug: hypeline-io-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hypeline Authentication
  slug: hypeline-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hypeline Domain Security
  slug: hypeline-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: hypeline-io
tags:
- Company
- MCP
- AI Agents
- Web Monitoring
- Change Detection
- Feed
- Event
website: https://hypeline.io/
---
