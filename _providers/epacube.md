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
- description: Provides SaaS pricing optimization tools for wholesale distributors via a RESTful API (details not publicly documented).
  name: epaCUBE API
  slug: epacube-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/epacube/hosts/epacube-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epacube-hosts.yml
- group: other
  href: https://artifacts.apis.io/epacube/vendors/epacube-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epacube-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://epacube.com/solutions/pricing-engine
- group: operate
  title: ''
  type: ChangeLog
  url: https://epacube.com/releases/march-2026-q1-3
- group: auth
  href: https://artifacts.apis.io/epacube/security/epacube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epacube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epacube.com
- group: docs
  title: ''
  type: Documentation
  url: https://epacube.com/resources
- group: company
  title: ''
  type: Blog
  url: https://epacube.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://epacube.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.cordance.co/cordanceprivacy
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://epacube.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: epaCUBE provides SaaS pricing optimization tools for wholesale distributors. Founded in 2001, the company offers solutions such as Profit Optimizer, Rebate Manager, Pricing Engine, and Product Data Manager to improve margins, automate pricing decisions, and simplify complex processes across HVAC, electrical, plumbing, industrial, and construction sectors.
image: https://cdn.prod.website-files.com/6937363125ef63806f39bf5a/699f7e9a153429d655e819d9_1200x630_logo.png
layout: provider
modified: '2026-12-01'
name: epaCUBE
nav: Providers
network: true
overview: 'epaCUBE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pricing, Profit Optimization, and Distribution Software.


  epaCUBE''s developer surface includes pricing, changelog, documentation, engineering blog, getting-started guide, and 5 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: epaCUBE Domain Security
  slug: epacube-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epacube
tags:
- Pricing
- Profit Optimization
- Distribution Software
website: https://epacube.com
---
