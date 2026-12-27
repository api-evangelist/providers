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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/chip/a2a/chip-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chip-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chip/well-known/chip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chip-well-known.yml
- group: other
  href: https://artifacts.apis.io/chip/hosts/chip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chip-hosts.yml
- group: other
  href: https://artifacts.apis.io/chip/vendors/chip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chip/security/chip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.chip-in.asia/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chip-in.asia
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chip-in.asia/chip-collect/overview/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chip-in.asia/chip-collect/overview/quickstart
- group: operate
  title: ''
  type: Support
  url: https://portal.chip-in.asia/collect/developers/api-keys
- group: company
  title: ''
  type: Blog
  url: https://blog.chip-in.asia
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CHIPAsia
created: '2026-10-08'
description: Chip provides a payment gateway API that enables businesses to accept payments online through various integrations and plugins. It offers a suite of endpoints for collecting payments, managing customers, handling webhooks, and accessing transaction data. The platform supports multiple SDKs and plugins for popular e‑commerce solutions, aiming to simplify payment processing for developers and merchants.
layout: provider
modified: '2026-10-08'
name: Chip
nav: Providers
network: true
overview: 'Chip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Chip''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chip/chip-2026-11-03T124050.png
security:
- kind: domain-security
  name: Chip Domain Security
  slug: chip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chip
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
