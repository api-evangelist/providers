---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only access to Withings health data via the MCP server.
  name: Withings MCP API
  slug: withings-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/withings-mcp-com/well-known/withings-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withings-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withings-mcp-com/hosts/withings-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withings-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withings-mcp-com/vendors/withings-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withings-mcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/withings-mcp-com/security/withings-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withings-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withings-mcp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://withings-mcp.com/.well-known/oauth-authorization-server
- group: start
  title: ''
  type: GettingStarted
  url: https://withings-mcp.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://withings-mcp.com/health
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akutishevsky/withings-mcp
coverage:
  checked: '2026-11-28'
  detail: Provider docs are HTML pages rendered with JavaScript and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts are available.
  evidence:
  - status: 200
    url: https://withings-mcp.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Withings MCP provides a free, open‑source remote MCP server that connects your Withings health devices to Claude, ChatGPT, or any MCP‑compatible client. It offers read‑only access to metrics such as sleep stages, weight, heart rate, activity, and more, enabling AI‑powered analysis without dashboards or data exports. The service runs at https://withings-mcp.com/mcp and uses OAuth 2.0 + PKCE for secure authentication.
layout: provider
modified: '2026-11-28'
name: Withings MCP
nav: Providers
network: true
overview: 'Withings MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health Data, OAuth, Open Source, Remote Server, and MCP.


  Withings MCP''s developer surface includes API reference, getting-started guide, support, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Withings MCP Domain Security
  slug: withings-mcp-com-domain-security
  summary_line: TLSv1.3
slug: withings-mcp-com
tags:
- Health Data
- OAuth
- Open Source
- Remote Server
- MCP
website: https://withings-mcp.com/
---
