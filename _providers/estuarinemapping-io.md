---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server that lets an AI assistant such as Claude or ChatGPT read the estuarine mapping guide and map syntax, draw a map from its text, open a map from an edit or view link, list the maps in '
  name: Estuarine mapping MCP Server
  slug: estuarinemapping-io-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/estuarinemapping-io/plans/estuarinemapping-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estuarinemapping-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/estuarinemapping-io/changelog/estuarinemapping-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/estuarinemapping-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/estuarinemapping-io/conventions/estuarinemapping-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/estuarinemapping-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/estuarinemapping-io/authentication/estuarinemapping-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estuarinemapping-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/estuarinemapping-io/scopes/estuarinemapping-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/estuarinemapping-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/estuarinemapping-io/lifecycle/estuarinemapping-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/estuarinemapping-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/estuarinemapping-io/conformance/estuarinemapping-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estuarinemapping-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/estuarinemapping-io/llms/estuarinemapping-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estuarinemapping-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/estuarinemapping-io/mcp/estuarinemapping-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/estuarinemapping-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/estuarinemapping-io/well-known/estuarinemapping-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estuarinemapping-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/estuarinemapping-io/hosts/estuarinemapping-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/estuarinemapping-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/estuarinemapping-io/vendors/estuarinemapping-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/estuarinemapping-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/estuarinemapping-io/security/estuarinemapping-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estuarinemapping-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.estuarinemapping.io/
- group: company
  title: ''
  type: About
  url: https://www.estuarinemapping.io/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.estuarinemapping.io/agents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.estuarinemapping.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.estuarinemapping.io/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.estuarinemapping.io/releases
- group: auth
  title: ''
  type: Compliance
  url: https://www.estuarinemapping.io/compliance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.estuarinemapping.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.estuarinemapping.io/privacy
created: '2026-12-25'
description: Estuarine mapping (estuarinemapping.io) is a free web tool for drawing estuarine maps online, either by hand or as plain text using its own map syntax. It supports facilitated workshop sessions with real-time collaboration, sharing via collaboration and view-only links, downloads (PNG, SVG, PDF, PowerPoint, text, CSV), and client-side encryption of maps. It publishes a remote MCP server so AI assistants such as Claude or ChatGPT can read the guide and syntax, draw, open, list and change maps. The Estuarine Mapping framework itself was developed by Professor Dave Snowden and The Cynefin Company; estuarinemapping.io is a community contribution by Viktor Cessan, independent of The Cynefin Company.
image: https://www.estuarinemapping.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server published by Estuarine mapping (estuarinemapping.io). Tool list captured verbatim from a live tools/list response on 2026-12-25 (HTTP 200, text/event-stream); documented at '
  name: Estuarine mapping MCP Server
  slug: estuarine-mapping-mcp-server
modified: '2026-12-25'
name: Estuarine mapping
nav: Providers
network: true
overview: 'Estuarine mapping is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Estuarine Mapping, Mapping, Collaboration, and Visualization.


  Estuarine mapping''s developer surface includes changelog, authentication, documentation, support, and 18 more developer resources.'
plans:
- name: Estuarine mapping Plans Pricing
  plan_count: 1
  slug: estuarinemapping-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Estuarine mapping Rate Limits
  slug: estuarinemapping-io-rate-limits
scopes:
- name: Estuarine mapping Scopes
  scope_count: 3
  slug: estuarinemapping-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 14.3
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
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Estuarine mapping Authentication
  slug: estuarinemapping-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Estuarine mapping Domain Security
  slug: estuarinemapping-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: estuarinemapping-io
tags:
- Company
- Estuarine Mapping
- Mapping
- Collaboration
- Visualization
- MCP
- Cynefin
website: https://www.estuarinemapping.io/
---
