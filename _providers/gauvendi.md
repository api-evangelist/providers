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
    agentic_commerce: platform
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
  score: 0.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gauvendi/llms/gauvendi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gauvendi-llms.txt
- group: agent
  href: https://artifacts.apis.io/gauvendi/well-known/gauvendi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gauvendi-well-known.yml
- group: other
  href: https://artifacts.apis.io/gauvendi/hosts/gauvendi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gauvendi-hosts.yml
- group: other
  href: https://artifacts.apis.io/gauvendi/vendors/gauvendi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gauvendi-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gauvendi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gauvendi.com/blog
- group: auth
  href: https://artifacts.apis.io/gauvendi/security/gauvendi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gauvendi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gauvendi.com/
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.gauvendi.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: GauVendi GmbH provides a sales operating platform that enables hotels to sell rooms in multiple ways through booking, distribution, and revenue optimization. The solution uses dynamic, AI‑ready inventory to create offers matched to guests' needs and reasons to stay.
image: https://static.wixstatic.com/media/95b6a3_f2b187a04f0641098596a8c1a36b9e0b~mv2.png/v1/fill/w_450,h_437,al_c/95b6a3_f2b187a04f0641098596a8c1a36b9e0b~mv2.png
layout: provider
modified: '2026-11-16'
name: GauVendi GmbH
nav: Providers
network: true
overview: 'GauVendi GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Distribution, and Revenue Optimization.


  GauVendi GmbH''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gauvendi/gauvendi-2026-12-08T211441.png
security:
- kind: domain-security
  name: GauVendi GmbH Domain Security
  slug: gauvendi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gauvendi
tags:
- Booking
- Distribution
- Revenue Optimization
website: https://gauvendi.com/
---
