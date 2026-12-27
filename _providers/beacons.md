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
- group: company
  title: ''
  type: Blog
  url: https://beacons.ai/i/blog
- group: agent
  href: https://artifacts.apis.io/beacons/llms/beacons-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beacons-llms.txt
- group: agent
  href: https://artifacts.apis.io/beacons/well-known/beacons-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beacons-well-known.yml
- group: other
  href: https://artifacts.apis.io/beacons/hosts/beacons-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beacons-hosts.yml
- group: other
  href: https://artifacts.apis.io/beacons/vendors/beacons-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beacons-vendors.yml
- group: auth
  href: https://artifacts.apis.io/beacons/security/beacons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacons-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beacons.ai/
coverage:
  checked: '2026-09-27'
  detail: Main site returns 403 and docs are not publicly accessible.
  evidence:
  - status: 403
    url: https://beacons.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Beacons provides a platform for creators to build mobile websites, link-in-bio pages, and monetization tools. It offers customizable landing pages, e‑commerce integration, and analytics, helping creators grow their audience and revenue through a single, easy‑to‑use interface.
layout: provider
modified: '2026-10-06'
name: Beacons
nav: Providers
network: true
overview: 'Beacons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Creators, Link-in-bio, and Monetization.


  Beacons'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beacons/beacons-2026-10-11T101701.png
security:
- kind: domain-security
  name: Beacons Domain Security
  slug: beacons-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beacons
tags:
- Company
- Mobile
- Creators
- Link-in-bio
- Monetization
website: https://beacons.ai/
---
