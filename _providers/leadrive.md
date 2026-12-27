---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/leadrive/plans/leadrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadrive-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/leadrive/hosts/leadrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadrive/vendors/leadrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadrive-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leadrive/security/leadrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadrive.io
coverage:
  checked: '2026-12-05'
  detail: The provider's website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://leadrive.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Leadrive provides an intelligent lead management platform for automotive dealerships, automating prospect responses, scheduling appointments, and centralising communications across calls, WhatsApp, Messenger and email. The solution uses AI to detect serious buyers, reply instantly, and securely store client data in Europe, complying with GDPR. It offers tiered pricing with a free trial, aiming to increase sales efficiency for garages and car dealers.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/1b249c99-c73c-4687-add2-49890d2f790f/id-preview-6f845716--0651de41-0958-49e1-8450-b869dfa46fa2.lovable.app-1773361434764.png
layout: provider
modified: '2026-12-05'
name: Leadrive
nav: Providers
network: true
overview: Leadrive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: Leadrive Plans Pricing
  plan_count: 3
  slug: leadrive-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadrive/leadrive-2026-12-08T224139.png
security:
- kind: domain-security
  name: Leadrive Domain Security
  slug: leadrive-domain-security
  summary_line: TLSv1.3 · HSTS
slug: leadrive
tags:
- Company
website: https://leadrive.io
---
