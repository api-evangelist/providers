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
  href: https://artifacts.apis.io/zuar/llms/zuar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zuar-llms.txt
- group: other
  href: https://artifacts.apis.io/zuar/hosts/zuar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zuar-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.zuar.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://community.zuar.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.zuar.com/industries/media
- group: start
  title: ''
  type: Login
  url: https://community.zuar.com/login
- group: auth
  href: https://artifacts.apis.io/zuar/security/zuar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zuar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zuar.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zuar.com/help
- group: operate
  title: ''
  type: Support
  url: https://www.zuar.com/help
- group: commercial
  href: https://artifacts.apis.io/zuar/terms/zuar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zuar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zuar/privacy/zuar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zuar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zuar/eligibility/zuar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zuar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zuar/ai-preferences/zuar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zuar-ai-preferences.yml
created: '2026-10-21'
description: Zuar provides end-to-end analytics solutions, automating data pipelines from ETL processes to visualization and end‑user access. Their platform enables organizations to integrate, transform, and deliver data efficiently, supporting robust reporting and business intelligence workflows across various industries.
image: https://zuar.com/img/logo-gradient-2.svg
layout: provider
modified: '2026-10-21'
name: Zuar
nav: Providers
network: true
overview: 'Zuar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Analytics, ETL, Business Intelligence, and Integration.


  Zuar''s developer surface includes engineering blog, documentation, support, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zuar/zuar-2026-11-03T150545.png
security:
- kind: domain-security
  name: Zuar Domain Security
  slug: zuar-domain-security
  summary_line: TLSv1.2 · DMARC
slug: zuar
tags:
- Data
- Analytics
- ETL
- Business Intelligence
- Integration
- Company
website: https://www.zuar.com/
---
