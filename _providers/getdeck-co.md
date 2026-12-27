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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Getdeck platform, described via MCP integration. No public OpenAPI spec found.
  name: Getdeck API
  slug: getdeck-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getdeck-co/plans/getdeck-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdeck-co-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/getdeck-co/hosts/getdeck-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdeck-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdeck-co/vendors/getdeck-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdeck-co-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://getdeck.co/pricing
- group: start
  title: ''
  type: Login
  url: https://getdeck.co/login
- group: other
  title: ''
  type: Leadership
  url: https://getdeck.co/categories/team
- group: company
  title: ''
  type: Blog
  url: https://getdeck.co/blog
- group: auth
  href: https://artifacts.apis.io/getdeck-co/security/getdeck-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdeck-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdeck.co/
coverage:
  checked: '2026-11-09'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is available; only MCP endpoint returns 405 to POST and 405 to tools/list.
  evidence:
  - status: 405
    url: https://getdeck.co/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Getdeck provides AI‑generated slide layouts and templates, exported as editable PPTX files. Users can browse hundreds of themes and categories, customize decks, and leverage the MCP integration to generate slide order and themes automatically. The platform offers a free tier with unlimited downloads and a Pro tier for advanced AI‑driven deck creation, targeting professionals needing fast, high‑quality presentation assets.
image: https://getdeck.co/opengraph-image?57e2e075d8dd400d
layout: provider
modified: '2026-11-09'
name: Getdeck
nav: Providers
network: true
overview: 'Getdeck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Slides, Templates, and Productivity.


  Getdeck''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Getdeck Plans Pricing
  plan_count: 3
  slug: getdeck-co-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 15.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/getdeck-co/getdeck-co-2026-12-08T212031.png
security:
- kind: domain-security
  name: Getdeck Domain Security
  slug: getdeck-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getdeck-co
tags:
- Artificial Intelligence
- Presentation
- Slides
- Templates
- Productivity
website: https://getdeck.co/
---
