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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/proto/hosts/proto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proto-hosts.yml
- group: other
  href: https://artifacts.apis.io/proto/vendors/proto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proto/security/proto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prototypes.fun/
- group: start
  title: ''
  type: Login
  url: https://app.prototypes.fun/
- group: start
  title: ''
  type: SignUp
  url: https://prototypes.fun/early-access
- group: other
  title: ''
  type: X
  url: https://x.com/proto_labs_inc
coverage:
  checked: '2026-12-23'
  detail: Proto's only public surface is a one-page JavaScript-rendered landing site at prototypes.fun with an early-access form for a closed design-agent pilot; it publishes no docs, pricing, terms or llms.txt, and the only API path seen, app.prototypes.fun/api/mcp, is unadvertised (405 to HEAD) and was not called.
  evidence:
  - status: 200
    url: https://prototypes.fun/
  - status: 200
    url: https://prototypes.fun/early-access
  - status: 404
    url: https://prototypes.fun/docs
  - status: 404
    url: https://docs.prototypes.fun/
  - status: 404
    url: https://prototypes.fun/llms.txt
  - status: 405
    url: https://app.prototypes.fun/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Proto is a San Francisco startup (Y Combinator Fall 2026) building "the designer's coding agent", an AI coding agent for product design that pairs the building capabilities of tools like Claude Code or Cursor with design features such as rapid visual ideation. The product is in a limited pilot with select users behind an early-access form, and the company publishes no public API, developer documentation, SDKs or pricing.
image: https://prototypes.fun/opengraph-image.jpg?opengraph-image.2u5yw35cmtw9v.jpg
layout: provider
modified: '2026-12-23'
name: Proto
nav: Providers
network: true
overview: 'Proto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Coding Agents, Design, and Prototyping.


  Proto''s developer surface includes signup flow and 6 more developer resources.'
plans:
- name: Proto Plans Pricing
  plan_count: 0
  slug: proto-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Proto Rate Limits
  slug: proto-rate-limits
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proto Domain Security
  slug: proto-domain-security
  summary_line: TLSv1.3 · HSTS
slug: proto
tags:
- Company
- Artificial Intelligence
- Coding Agents
- Design
- Prototyping
- Y Combinator
website: https://www.prototypes.fun/
---
