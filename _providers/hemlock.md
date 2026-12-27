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
  href: https://artifacts.apis.io/hemlock/hosts/hemlock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemlock-hosts.yml
- group: other
  href: https://artifacts.apis.io/hemlock/vendors/hemlock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemlock-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hemlock.inc/media/hemlock_bulb_case_study_v5.mp4
- group: auth
  href: https://artifacts.apis.io/hemlock/security/hemlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemlock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hemlock.inc
- group: operate
  title: ''
  type: Contact
  url: https://hemlock.inc/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hemlock-industries-inc
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/hemlock
created: '2026-12-16'
description: Hemlock (Hemlock Industries, Inc.) is a San Francisco data foundry for physical AI, backed by Y Combinator (Fall 2026 batch). It equips skilled workers with egocentric video capture gear and the Bracelet, its proprietary EMG wearable, to record how they use their hands, and sells egocentric video with synchronized contact and force annotations as training data for robotics and physical AI models. Hemlock publishes no public API, developer portal or API documentation; data access is arranged through its contact form.
image: https://hemlock.inc/brand/brand-mark.png
layout: provider
modified: '2026-12-16'
name: Hemlock
nav: Providers
network: true
overview: Hemlock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Robotics, Training Data, and Egocentric Video.
plans:
- name: Hemlock Plans Pricing
  plan_count: 0
  slug: hemlock-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Hemlock Rate Limits
  slug: hemlock-rate-limits
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hemlock Domain Security
  slug: hemlock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hemlock
tags:
- Company
- Physical AI
- Robotics
- Training Data
- Egocentric Video
- Wearables
- EMG
- Y Combinator
website: https://hemlock.inc
---
