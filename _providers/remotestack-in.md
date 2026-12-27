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
  href: https://artifacts.apis.io/remotestack-in/llms/remotestack-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remotestack-in-llms.txt
- group: other
  href: https://artifacts.apis.io/remotestack-in/hosts/remotestack-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remotestack-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/remotestack-in/vendors/remotestack-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remotestack-in-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://remotestack.in/jobs/dept/support
- group: start
  title: ''
  type: Login
  url: https://remotestack.in/signin
- group: company
  title: ''
  type: Blog
  url: https://remotestack.in/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://remotestack.in/onboarding
- group: auth
  href: https://artifacts.apis.io/remotestack-in/security/remotestack-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remotestack-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remotestack.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remotestack.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remotestack.in/terms
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.remotestack.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RemoteStack is a job board platform that aggregates remote job listings from multiple ATS sources, verifies each posting, and offers an AutoApply service that rewrites resumes and applies on behalf of users. It emphasizes direct links to hiring companies, no ghost jobs, and provides AI‑assisted matching and resume optimization for remote professionals worldwide.
image: https://remotestack.in/og-image.png
layout: provider
modified: '2026-11-23'
name: RemoteStack
nav: Providers
network: true
overview: 'RemoteStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Jobs, Job Board, Artificial Intelligence, Automation, and Hiring.


  RemoteStack''s developer surface includes support, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RemoteStack Domain Security
  slug: remotestack-in-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remotestack-in
tags:
- Remote Jobs
- Job Board
- Artificial Intelligence
- Automation
- Hiring
website: https://remotestack.in/
---
