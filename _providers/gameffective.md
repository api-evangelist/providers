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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Centrical provides a workforce orchestration platform with AI‑driven coaching, micro‑learning, and performance management.
  name: Centrical API
  slug: centrical-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gameffective/well-known/gameffective-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameffective-well-known.yml
- group: other
  href: https://artifacts.apis.io/gameffective/hosts/gameffective-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gameffective-hosts.yml
- group: other
  href: https://artifacts.apis.io/gameffective/vendors/gameffective-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gameffective-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centrical.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centrical.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://centrical.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/centrical
- group: auth
  href: https://artifacts.apis.io/gameffective/security/gameffective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameffective-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centrical.com
coverage:
  checked: '2026-12-02'
  detail: Pricing page provides API information but no machine‑readable OpenAPI or other contract is available.
  evidence:
  - status: 200
    url: https://centrical.com/get-pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Centrical (formerly GamEffective) provides a workforce orchestration platform that helps companies empower their employees, improve engagement, and boost productivity. The solution combines AI‑driven coaching, micro‑learning, performance management, and gamification to deliver real‑time insights and personalized development for frontline teams across industries such as retail, contact‑center, and healthcare. Founded in 2013, Centrical enables organizations to align business goals with employee experience, offering tools for managers to track performance, deliver training, and recognize achievements.
image: https://centrical.com/wp-content/uploads/2026/10/centrical-home-share.jpg
layout: provider
modified: '2026-12-02'
name: Centrical
nav: Providers
network: true
overview: 'Centrical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Workforce, Employee Experience, Gamification, AI Coaching, and Performance Management.


  Centrical''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gameffective/gameffective-2026-12-08T211337.png
security:
- kind: domain-security
  name: Centrical Domain Security
  slug: gameffective-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gameffective
tags:
- Workforce
- Employee Experience
- Gamification
- AI Coaching
- Performance Management
website: https://centrical.com
---
