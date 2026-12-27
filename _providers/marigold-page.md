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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/marigold-page/llms/marigold-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marigold-page-llms.txt
- group: agent
  href: https://artifacts.apis.io/marigold-page/well-known/marigold-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marigold-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/marigold-page/hosts/marigold-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marigold-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/marigold-page/vendors/marigold-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marigold-page-vendors.yml
- group: build
  href: https://artifacts.apis.io/marigold-page/packages/marigold-page-packages.yml
  title: ''
  type: SDKs
  url: packages/marigold-page-packages.yml
- group: build
  href: https://artifacts.apis.io/marigold-page/packages/marigold-page-packages.yml
  title: ''
  type: Packages
  url: packages/marigold-page-packages.yml
- group: auth
  href: https://artifacts.apis.io/marigold-page/security/marigold-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marigold-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marigold.page/
- group: docs
  title: ''
  type: Documentation
  url: https://marigold.page/draft/setup.md?ref=site-hero
- group: commercial
  title: ''
  type: Pricing
  url: https://marigold.page/cloud
- group: operate
  title: ''
  type: Support
  url: https://marigold.page/login
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://marigold.page/api/graphql
  - status: 401
    url: https://marigold.page/api/mcp
  - status: 200
    url: https://marigold.page/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Marigold provides a local review loop for developers and AI coding agents, enabling interactive artifact commenting and revision directly in the browser. It offers an open‑source, MIT‑licensed tool that runs on your machine, integrates with agents to draft, comment, and revise code, and supports installation via npm. The platform showcases features like real‑time code review, automated scoring, and customizable workflows, aiming to streamline developer productivity and AI‑assisted coding.
image: https://marigold.page/opengraph-image.png?f89ef2f984495dc4
layout: provider
modified: '2026-11-17'
name: Marigold
nav: Providers
network: true
overview: 'Marigold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Artificial Intelligence, Code Review, Open Source, and Productivity.


  Marigold''s developer surface includes documentation, pricing, support, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marigold-page/marigold-page-2026-12-08T230114.png
security:
- kind: domain-security
  name: Marigold Domain Security
  slug: marigold-page-domain-security
  summary_line: TLSv1.3 · HSTS
slug: marigold-page
tags:
- Developer Tools
- Artificial Intelligence
- Code Review
- Open Source
- Productivity
website: https://marigold.page/
---
