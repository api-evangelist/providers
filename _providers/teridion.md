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
- group: other
  href: https://artifacts.apis.io/teridion/vendors/teridion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teridion-vendors.yml
- group: agent
  href: https://artifacts.apis.io/teridion/well-known/teridion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teridion-well-known.yml
- group: other
  href: https://artifacts.apis.io/teridion/hosts/teridion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teridion-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teridion.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teridion.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.teridion.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.teridion.com/blog/
- group: auth
  href: https://artifacts.apis.io/teridion/security/teridion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teridion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teridion.com/
created: '2026-12-23'
description: Teridion provides an AI‑powered Network‑as‑a‑Service (NaaS) platform that delivers resilient, high‑performance connectivity across global cloud providers and over 500 PoPs. It enables enterprises, telcos and managed service providers to bypass latency, outages and complex routing challenges with a single‑click WAN solution, offering rapid deployment, cost‑effective routing, encrypted traffic and 24/7 support.
image: https://www.teridion.com/wp-content/uploads/2023/04/squares.svg
layout: provider
modified: '2026-12-23'
name: Teridion
nav: Providers
network: true
overview: 'Teridion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Cloud, Artificial Intelligence, and WAN.


  Teridion''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teridion Domain Security
  slug: teridion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teridion
tags:
- Company
- Networking
- Cloud
- Artificial Intelligence
- WAN
website: https://www.teridion.com/
---
