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
- description: API for accessing UX Jobs developer resources and job data.
  name: UX Jobs Developer API
  slug: ux-jobs-developer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/uxjobs-io/llms/uxjobs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uxjobs-io-llms.txt
- group: other
  href: https://artifacts.apis.io/uxjobs-io/hosts/uxjobs-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uxjobs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/uxjobs-io/vendors/uxjobs-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uxjobs-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobs.uxjobs.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobs.uxjobs.io/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jobs.uxjobs.io/developers/
- group: auth
  href: https://artifacts.apis.io/uxjobs-io/security/uxjobs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uxjobs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uxjobs.io/
coverage:
  checked: '2026-11-27'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://jobs.uxjobs.io/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UX Jobs aggregates daily UX, product design and research job listings from over 60 company career pages, providing a centralized board for designers to discover new opportunities. The platform curates roles from sources like Greenhouse, Lever, Ashby, Workday and others, updating the listings each day to help professionals stay informed about the latest openings in the UX and product design field.
image: https://jobs.uxjobs.io/og-social.jpg
layout: provider
modified: '2026-11-27'
name: UX Jobs
nav: Providers
network: true
overview: UX Jobs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UX, Job, Design, and Aggregator.
random_paper: 8
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UX Jobs Domain Security
  slug: uxjobs-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uxjobs-io
tags:
- Company
- UX
- Job
- Design
- Aggregator
website: https://uxjobs.io/
---
