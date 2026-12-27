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
  href: https://artifacts.apis.io/huntboard-ai/hosts/huntboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huntboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/huntboard-ai/vendors/huntboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huntboard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huntboard.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://huntboard.ai/jobs/pune/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huntboard.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://huntboard.ai/blog
- group: auth
  href: https://artifacts.apis.io/huntboard-ai/security/huntboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huntboard.ai/
coverage:
  checked: '2026-11-12'
  detail: The provider's site https://huntboard.ai/api returns 404, indicating no public API documentation or contract is available.
  evidence:
  - status: 404
    url: https://huntboard.ai/api
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: HuntBoard is an AI‑powered job search assistant that helps users find their next role. Users upload a CV, which the platform analyses to build a detailed search profile including target job titles, locations, and seniority. HuntBoard then scans public job listings from sources like LinkedIn, Greenhouse, Lever, Ashby, Comeet, Workable, and SmartRecruiters, scoring each match from 0 to 10. The service operates independently and does not sell or share user data, offering privacy‑focused features and a simple board to track applications.
layout: provider
modified: '2026-11-11'
name: HuntBoard
nav: Providers
network: true
overview: 'HuntBoard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, ATS Integration, and Job Matching.


  HuntBoard''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/huntboard-ai/huntboard-ai-2026-12-08T215451.png
security:
- kind: domain-security
  name: HuntBoard Domain Security
  slug: huntboard-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huntboard-ai
tags:
- Job Search
- ATS Integration
- Job Matching
website: https://huntboard.ai/
---
