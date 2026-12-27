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
- description: Provides backend‑as‑a‑service no‑code platform; API details announced in newsroom post.
  name: Ntuple API
  slug: ntuple-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/synctree101/plans/synctree101-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synctree101-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/synctree101/hosts/synctree101-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synctree101-hosts.yml
- group: other
  href: https://artifacts.apis.io/synctree101/vendors/synctree101-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synctree101-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synctree101.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.synctree101.com/pricing-copy
- group: company
  title: ''
  type: Newsroom
  url: https://www.synctree101.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://blog.synctree101.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.synctree101.com/getting-started
- group: auth
  href: https://artifacts.apis.io/synctree101/security/synctree101-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synctree101-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synctree101.com/
- group: other
  href: https://artifacts.apis.io/synctree101/privacy/synctree101-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synctree101-privacy-policy.yml
created: '2026-10-21'
description: SyncTree (Ntuple) provides a no‑code backend development solution, enabling developers to build cloud‑based SaaS applications without installing or configuring servers. It offers block‑based visual tools for logic, data processing, and database management, targeting rapid prototyping and production workloads. The platform emphasizes ease of use, scalability, and integration with modern APIs, positioning itself as a backend‑as‑a‑service for startups and enterprises alike.
image: https://cdn.prod.website-files.com/6434d36589525a19c7e72625/648962575750fdf838dd41e9_hero_graphic_ko-p-1080.png
layout: provider
modified: '2026-10-21'
name: Ntuple
nav: Providers
network: true
overview: 'Ntuple is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backend, No-Code, and Software-as-a-Service.


  Ntuple''s developer surface includes pricing, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Ntuple Plans Pricing
  plan_count: 5
  slug: synctree101-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ntuple Domain Security
  slug: synctree101-domain-security
  summary_line: TLSv1.3
slug: synctree101
tags:
- Company
- Backend
- No-Code
- Software-as-a-Service
website: https://synctree101.com/
---
