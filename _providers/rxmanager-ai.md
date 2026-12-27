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
- description: RxManager offers a pharmacy benefits intelligence API as described in the Getting Started documentation.
  name: RxManager API
  slug: rxmanager-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rxmanager-ai/llms/rxmanager-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rxmanager-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rxmanager-ai/hosts/rxmanager-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rxmanager-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxmanager-ai/vendors/rxmanager-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rxmanager-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rxmanager.ai/security
- group: start
  title: ''
  type: GettingStarted
  url: https://rxmanager.ai/premiere/get-started
- group: auth
  href: https://artifacts.apis.io/rxmanager-ai/security/rxmanager-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxmanager-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rxmanager.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rxmanager.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rxmanager.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rxmanager.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://rxmanager.ai/contact
created: '2026-11-23'
description: RxManager provides pharmacy benefits intelligence for plan sponsors, offering a clear view of pharmacy benefit contracts, cost drivers, and renewal data. The platform helps benefits teams audit, compare, and negotiate with PBMs, delivering actionable insights, evidence-based metrics, and a centralized workspace for managing plan information.
layout: provider
modified: '2026-11-23'
name: RxManager
nav: Providers
network: true
overview: 'RxManager is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy Benefits and Plan Sponsors.


  RxManager''s developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RxManager Domain Security
  slug: rxmanager-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rxmanager-ai
tags:
- Pharmacy Benefits
- Plan Sponsors
website: https://rxmanager.ai/
---
