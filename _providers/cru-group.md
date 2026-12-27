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
- description: CRU Teknik Beton focuses on construction engineering services.
  name: CRU Teknik Beton API
  slug: cru-teknik-beton-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cru-group/hosts/cru-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cru-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/cru-group/vendors/cru-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cru-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cru-group.com/news
- group: auth
  href: https://artifacts.apis.io/cru-group/security/cru-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cru-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cru-group.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cru-group.com/page/about
- group: operate
  title: ''
  type: Contact
  url: https://www.cru-group.com/contact
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.cru-group.com/business/cru-teknik-beton
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: CRU Group is an engineering group serving oilfield services, infrastructure, industrial solutions, agriculture, environment and mining. The company operates across multiple regions including Libya and Turkey, offering projects, investments and a range of business units such as CRU Teknik Beton, Agromila, Glanco, Mincore, and Arccon. It provides comprehensive solutions in construction, agricultural technology, and environmental services, aiming to deliver sustainable development and innovative engineering across its diversified portfolio.
image: https://www.cru-group.com/assets/hero/hero-1.webp?v=0.1.164
layout: provider
modified: '2026-11-29'
name: CRU Group
nav: Providers
network: true
overview: 'CRU Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Oilfield, Infrastructure, Agriculture, and Environment.


  CRU Group''s developer surface includes documentation and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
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
security:
- kind: domain-security
  name: CRU Group Domain Security
  slug: cru-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cru-group
tags:
- Engineering
- Oilfield
- Infrastructure
- Agriculture
- Environment
- Mining
website: https://www.cru-group.com
---
