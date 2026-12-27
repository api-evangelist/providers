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
- description: ResumeQuick offers an API, but no public machine‑readable contract was found.
  name: ResumeQuick API
  slug: resumequick-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/resumequick-app/llms/resumequick-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resumequick-app-llms.txt
- group: other
  href: https://artifacts.apis.io/resumequick-app/hosts/resumequick-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resumequick-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/resumequick-app/vendors/resumequick-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resumequick-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/resumequick-app/security/resumequick-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resumequick-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resumequick.app/
- group: company
  title: ''
  type: About
  url: https://resumequick.app/en/about
- group: company
  title: ''
  type: Blog
  url: https://resumequick.app/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resumequick.app/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resumequick.app/en/terms
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was discovered.
  evidence:
  - status: 200
    url: https://resumequick.app/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ResumeQuick is a web‑based platform that helps job seekers quickly create professional resumes, automatically matches them with relevant job openings, and provides interview preparation and salary‑negotiation guidance. Launched in 2025, the service supports 12 languages, offers free and paid plans, and integrates with popular ATS and career tools to streamline the job‑search process.
image: https://resumequick.app/en/og/home.png
layout: provider
modified: '2026-11-23'
name: ResumeQuick
nav: Providers
network: true
overview: 'ResumeQuick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Resume Builder, Career Coaching, Artificial Intelligence, and Software-as-a-Service.


  ResumeQuick''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResumeQuick Domain Security
  slug: resumequick-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resumequick-app
tags:
- Job Search
- Resume Builder
- Career Coaching
- Artificial Intelligence
- Software-as-a-Service
website: https://resumequick.app/
---
