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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aurate/llms/aurate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aurate-llms.txt
- group: agent
  href: https://artifacts.apis.io/aurate/well-known/aurate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aurate-well-known.yml
- group: other
  href: https://artifacts.apis.io/aurate/hosts/aurate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurate-hosts.yml
- group: other
  href: https://artifacts.apis.io/aurate/vendors/aurate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurate-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://auratenewyork.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://auratenewyork.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/aurate/security/aurate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auratenewyork.com/
created: '2026-09-26'
description: Aurate New York is a sustainable fine jewelry brand offering ethically sourced, lab‑grown diamond and gemstone pieces. Their collections emphasize eco‑friendly materials, recycled gold, and customizable designs that reflect personal stories and values.
image: http://auratenewyork.com/cdn/shop/t/35/assets/og-image.png?v=57472515067479349441773774059
layout: provider
modified: '2026-09-26'
name: Aurate
nav: Providers
network: true
overview: 'Aurate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Jewelry, Sustainable, Ethical, and E-Commerce.


  Aurate''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/aurate/aurate-2026-10-11T100856.png
security:
- kind: domain-security
  name: Aurate Domain Security
  slug: aurate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aurate
tags:
- Company
- Jewelry
- Sustainable
- Ethical
- E-Commerce
website: https://auratenewyork.com/
---
