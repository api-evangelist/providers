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
    consent_identity: deployed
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API providing security incident data across Nigeria.
  name: OpenWatch API
  slug: openwatch-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/openwatch-ng/plans/openwatch-ng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openwatch-ng-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openwatch-ng/llms/openwatch-ng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwatch-ng-llms.txt
- group: agent
  href: https://artifacts.apis.io/openwatch-ng/mcp/openwatch-ng-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwatch-ng-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openwatch-ng/well-known/openwatch-ng-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openwatch-ng-well-known.yml
- group: other
  href: https://artifacts.apis.io/openwatch-ng/hosts/openwatch-ng-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwatch-ng-hosts.yml
- group: other
  href: https://artifacts.apis.io/openwatch-ng/vendors/openwatch-ng-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openwatch-ng-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openwatch.ng/terms
- group: auth
  title: ''
  type: Security
  url: https://www.openwatch.ng/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openwatch.ng/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openwatch.ng/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.openwatch.ng/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.openwatch.ng/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.openwatch.ng/changelog
- group: auth
  href: https://artifacts.apis.io/openwatch-ng/security/openwatch-ng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwatch-ng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwatch.ng/
coverage:
  checked: '2026-11-20'
  detail: Docs are publicly available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://www.openwatch.ng/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OpenWatch provides a live map, real-time email alerts, and a developer API delivering security incident data across Nigeria. It aggregates local news, official statements, and social media sources to offer ground‑truth intelligence without waiting for analyst reports, enabling developers to integrate up‑to‑date threat information into their applications.
image: https://www.openwatch.ng/opengraph-image?1313e3b7cdbe6fff
layout: provider
mcp_servers:
- description: Remote MCP server at api.openwatch.ng.
  name: OpenWatch MCP Server
  slug: openwatch-ng-mcp-yml
modified: '2026-11-20'
name: OpenWatch
nav: Providers
network: true
overview: 'OpenWatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, OSINT, Nigeria, and Real-Time.


  OpenWatch''s developer surface includes pricing, documentation, changelog, and 12 more developer resources.'
plans:
- name: OpenWatch Plans Pricing
  plan_count: 5
  slug: openwatch-ng-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenWatch Domain Security
  slug: openwatch-ng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openwatch-ng
tags:
- Security
- OSINT
- Nigeria
- Real-Time
website: https://openwatch.ng/
---
