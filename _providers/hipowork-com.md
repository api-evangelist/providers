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
- description: API for HiPo Work platform
  name: HiPo Work API
  slug: hipo-work-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/hipowork-com/conformance/hipowork-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hipowork-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/hipowork-com/hosts/hipowork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hipowork-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hipowork-com/security/hipowork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hipowork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hipowork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hipowork.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hipowork.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hipowork.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hipowork.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://hipowork.com/login
created: '2026-11-11'
description: HiPo Work is a platform that transforms resumes into AI‑readable semantic assets. Users upload their CVs, which are vectorized and enriched with high‑precision technical tags, enabling large language models like Claude, Cursor, and CodeX to instantly index and retrieve relevant experience. The service matches candidates with job opportunities, offering privacy‑preserving data handling and AI‑driven recommendations, while supporting developers via an Agent integration API.
layout: provider
modified: '2026-11-11'
name: HiPo Work
nav: Providers
network: true
overview: 'HiPo Work is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Resume, Job Matching, Platform, and Chinese.


  HiPo Work''s developer surface includes documentation, signup flow, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 16.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hipowork-com/hipowork-com-2026-12-08T214727.png
security:
- kind: domain-security
  name: HiPo Work Domain Security
  slug: hipowork-com-domain-security
  summary_line: TLSv1.3
slug: hipowork-com
tags:
- Artificial Intelligence
- Resume
- Job Matching
- Platform
- Chinese
website: https://hipowork.com/
---
