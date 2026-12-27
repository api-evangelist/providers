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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/spinintech-com/llms/spinintech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinintech-com-llms.txt
- group: other
  href: https://artifacts.apis.io/spinintech-com/hosts/spinintech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spinintech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spinintech-com/vendors/spinintech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spinintech-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spinintech.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.spinintech.com/news
- group: auth
  href: https://artifacts.apis.io/spinintech-com/security/spinintech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinintech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spinintech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spinintech.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spinintech.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.spinintech.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.spinintech.com/news-events
- group: other
  href: https://artifacts.apis.io/spinintech-com/privacy/spinintech-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spinintech-com-privacy-policy.yml
created: '2026-10-24'
description: SPiN (Space Products and Innovation) offers modularity-as-a-service for satellite manufacturing. Founded in 2015, the company provides a plug‑and‑play intelligent data node (MA61C) and model‑based system engineering to reduce satellite design costs, production expenses, and integration time. Their services span hardware integration, software architecture, and ground‑support equipment, aiming to democratize access to space for manufacturers of all sizes.
layout: provider
modified: '2026-10-24'
name: SPiN
nav: Providers
network: true
overview: 'SPiN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Modularity, and Engineering.


  SPiN''s developer surface includes documentation, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spinintech-com/spinintech-com-2026-11-03T143650.png
security:
- kind: domain-security
  name: SPiN Domain Security
  slug: spinintech-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spinintech-com
tags:
- Company
- Space
- Satellite
- Modularity
- Engineering
website: https://www.spinintech.com/
---
