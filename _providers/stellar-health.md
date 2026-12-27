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
- group: agent
  href: https://artifacts.apis.io/stellar-health/llms/stellar-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellar-health-llms.txt
- group: other
  href: https://artifacts.apis.io/stellar-health/hosts/stellar-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellar-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellar-health/vendors/stellar-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellar-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://stellarhealth.com/Media
- group: auth
  href: https://artifacts.apis.io/stellar-health/security/stellar-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellar-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellarhealth.com/
coverage:
  checked: '2026-12-18'
  detail: Provider website presents HTML without machine‑readable API specifications or documentation host.
  evidence:
  - status: 200
    url: https://stellarhealth.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Stellar Health is a healthcare technology company committed to revolutionizing value‑based care. Its mission is to empower healthcare providers with technology, insights, and incentives to deliver exceptional value‑based care and improve patient outcomes. The company partners with payors and providers to simplify, enable, and reward high‑quality care delivery across the United States.
image: https://stellarhealth.com/wp-content/uploads/2020/05/Stellar_Excelsior-4.png
layout: provider
modified: '2026-12-18'
name: Stellar Health
nav: Providers
network: true
overview: Stellar Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Value-Based Care, Payors, Providers, Platform, and Quality Improvement.
random_paper: 34
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Stellar Health Domain Security
  slug: stellar-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellar-health
tags:
- Value-Based Care
- Payors
- Providers
- Platform
- Quality Improvement
- Risk Adjustment
- Total Cost of Care
website: https://stellarhealth.com/
---
