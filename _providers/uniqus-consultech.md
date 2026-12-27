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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/uniqus-consultech/hosts/uniqus-consultech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniqus-consultech-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uniqus.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://uniqus.com/insight/blog/supply-chain-resilience/
- group: auth
  href: https://artifacts.apis.io/uniqus-consultech/security/uniqus-consultech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniqus-consultech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uniqus.com
coverage:
  checked: '2026-12-25'
  detail: The provider's website offers no machine‑readable API specification despite public pages.
  evidence:
  - status: 200
    url: https://uniqus.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Uniqus Consultech is an AI and tech‑enabled global consulting company that delivers AI consulting services, accounting, and reporting expertise to enterprises worldwide. Leveraging cutting‑edge machine learning, data analytics, and automation, Uniqus helps clients transform operations, improve decision‑making, and accelerate digital innovation across industries.
image: https://uniqus.com/wp-content/uploads/2025/02/reporting-universe-image.png
layout: provider
modified: '2026-12-24'
name: Uniqus Consultech
nav: Providers
network: true
overview: 'Uniqus Consultech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consulting, Automation, and Data Analytics.


  Uniqus Consultech''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.54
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uniqus Consultech Domain Security
  slug: uniqus-consultech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uniqus-consultech
tags:
- Company
- Artificial Intelligence
- Consulting
- Automation
- Data Analytics
website: https://uniqus.com
---
