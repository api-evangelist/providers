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
- description: Public job listing API (no machine-readable contract found)
  name: BDJobs API
  slug: bdjobs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bdjobs/hosts/bdjobs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bdjobs-hosts.yml
- group: other
  href: https://artifacts.apis.io/bdjobs/vendors/bdjobs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bdjobs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bdjobs/security/bdjobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bdjobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bdjobs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bdjobs.com/h/
- group: company
  title: ''
  type: AboutUs
  url: https://bdjobs.com/h/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bdjobs.com/h/terms-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bdjobs.com/h/policy
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered on the site or API host.
  evidence:
  - status: 200
    url: https://bdjobs.com/h/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Bdjobs.com Ltd. is the first and leading career management site in Bangladesh, launched in July 2000. It connects job seekers with employers across the country, offering a wide range of job listings, career resources, and recruitment services. The platform aims to bring internet technology into mainstream business and economic life, helping users manage their careers efficiently while enabling employers to save time and money through streamlined recruiting processes.
layout: provider
modified: '2026-11-16'
name: BDJobs
nav: Providers
network: true
overview: 'BDJobs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  BDJobs'' developer surface includes documentation and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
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
security:
- kind: domain-security
  name: BDJobs Domain Security
  slug: bdjobs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bdjobs
tags:
- Company
website: https://bdjobs.com/
---
