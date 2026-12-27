---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Hutch data workspace, documented at https://hutchdb.com/docs
  name: Hutch API
  slug: hutch-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hutchdb-com/plans/hutchdb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hutchdb-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hutchdb-com/llms/hutchdb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hutchdb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hutchdb-com/well-known/hutchdb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hutchdb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hutchdb-com/hosts/hutchdb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hutchdb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hutchdb-com/vendors/hutchdb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hutchdb-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hutchdb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hutchdb.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hutchdb.com/pricing
- group: start
  title: ''
  type: Login
  url: https://hutchdb.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://hutchdb.com/docs
- group: auth
  href: https://artifacts.apis.io/hutchdb-com/security/hutchdb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hutchdb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hutchdb.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation is available at https://hutchdb.com/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://hutchdb.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hutch provides a shared workspace where AI agents and teams store and collaborate on data such as tables, kanbans, calendars, and galleries. It offers an open‑source core under AGPL‑3, runs on PostgreSQL, and exposes data over a simple MCP protocol that agents can read and write without schemas. The hosted service is operated by Expedited Security Inc., with free self‑hosting options and a pricing page for paid plans.
image: https://hutchdb.com/og-image.png
layout: provider
modified: '2026-11-11'
name: Hutch
nav: Providers
network: true
overview: 'Hutch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workspace, Open Source, and Data Collaboration.


  Hutch''s developer surface includes pricing, documentation, and 10 more developer resources.'
plans:
- name: Hutch Plans Pricing
  plan_count: 2
  slug: hutchdb-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hutchdb-com/hutchdb-com-2026-12-08T215519.png
security:
- kind: domain-security
  name: Hutch Domain Security
  slug: hutchdb-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hutchdb-com
tags:
- Company
- Artificial Intelligence
- Workspace
- Open Source
- Data Collaboration
website: https://hutchdb.com/
---
