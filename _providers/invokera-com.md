---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Invokera provides a platform that turns a project URL into tools usable by AI agents, offering a REST API documented at the public docs site.
  name: Invokera API
  slug: invokera-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/invokera-com/mcp/invokera-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/invokera-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/invokera-com/plans/invokera-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invokera-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/invokera-com/llms/invokera-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invokera-com-llms.txt
- group: other
  href: https://artifacts.apis.io/invokera-com/hosts/invokera-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invokera-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invokera-com/vendors/invokera-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invokera-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/invokera-com/security/invokera-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invokera-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invokera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://invokera.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://invokera.com/app/
- group: commercial
  title: ''
  type: Pricing
  url: https://invokera.com/pricing
- group: other
  title: ''
  type: Directory
  url: https://invokera.com/directory
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the documented API host.
  evidence:
  - status: 0
    url: https://api.invokera.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Invokera provides a platform that turns a project URL into tools usable by AI agents. It offers a Claude Skill, an MCP server, and a REST API, enabling agents like Claude and Cursor to interact with projects via generated APIs. Users can import OpenAPI specs, curl commands, or Postman collections, and obtain hosted or self‑hosted endpoints. The service includes a public directory, pricing plans, and documentation for quick start, import, domain verification, and automation.
layout: provider
modified: '2026-10-29'
name: invokera-com
nav: Providers
network: true
overview: 'invokera-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Platform, Tools, and Integration.


  invokera-com''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: invokera-com Plans Pricing
  plan_count: 3
  slug: invokera-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: invokera-com Rate Limits
  slug: invokera-com-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invokera-com/invokera-com-2026-11-03T134009.png
security:
- kind: authentication
  name: invokera-com Authentication
  slug: invokera-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: invokera-com Domain Security
  slug: invokera-com-domain-security
  summary_line: TLSv1.3
slug: invokera-com
tags:
- Artificial Intelligence
- Automation
- Platform
- Tools
- Integration
- Company
website: https://invokera.com/
---
