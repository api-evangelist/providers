---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tseha provides a governed development‑context platform exposing the Model Context Protocol (MCP).
  name: Tseha API
  slug: tseha-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tseha-io/plans/tseha-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tseha-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tseha-io/mcp/tseha-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tseha-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tseha-io/well-known/tseha-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tseha-io-security.txt
- group: agent
  href: https://artifacts.apis.io/tseha-io/well-known/tseha-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tseha-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tseha-io/hosts/tseha-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tseha-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tseha-io/vendors/tseha-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tseha-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tseha.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://tseha.io/status
- group: auth
  title: ''
  type: Security
  url: https://tseha.io/security
- group: auth
  href: https://artifacts.apis.io/tseha-io/security/tseha-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tseha-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tseha-io/security/tseha-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tseha-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tseha.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tseha.io/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tseha.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tseha.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tseha.io/pricing
coverage:
  checked: '2026-11-27'
  detail: Docs are served as a JavaScript‑rendered single‑page app with no static spec.
  evidence:
  - status: 200
    url: https://tseha.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Tseha provides a governed development‑context platform that centralises engineering standards, component definitions and architectural rules, exposing them via the Model Context Protocol (MCP) so AI coding agents such as Claude Code, Cursor or GitHub Copilot can query and follow a team’s conventions automatically. It offers free and paid plans, integrates with repositories through .mcp.json, and aims to streamline AI‑assisted software development.
image: https://tseha.io/opengraph-image?94c7b755dac0504d
layout: provider
mcp_servers:
- description: Remote MCP server at tseha.io.
  name: Tseha MCP Server
  slug: tseha-io-mcp-yml
modified: '2026-11-27'
name: Tseha
nav: Providers
network: true
overview: 'Tseha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, Standards, MCP, and Platform.


  Tseha''s developer surface includes support, documentation, pricing, and 13 more developer resources.'
plans:
- name: Tseha Plans Pricing
  plan_count: 3
  slug: tseha-io-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 70.0
    operational_transparency: 23.8
  previous_composite: 24.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tseha Domain Security
  slug: tseha-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tseha Vulnerability Disclosure
  slug: tseha-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tseha-io
tags:
- Artificial Intelligence
- Development
- Standards
- MCP
- Platform
website: https://tseha.io/
---
