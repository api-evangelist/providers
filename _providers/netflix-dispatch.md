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
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dispatch provides a data orchestration platform for wealth and asset managers.
  name: Dispatch API
  slug: dispatch-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/netflix-dispatch/well-known/netflix-dispatch-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netflix-dispatch-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/netflix-dispatch/well-known/netflix-dispatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netflix-dispatch-well-known.yml
- group: other
  href: https://artifacts.apis.io/netflix-dispatch/hosts/netflix-dispatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netflix-dispatch-hosts.yml
- group: other
  href: https://artifacts.apis.io/netflix-dispatch/vendors/netflix-dispatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netflix-dispatch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dispatch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dispatch.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.dispatch.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dispatch.io/products/client-onboarding
- group: auth
  href: https://artifacts.apis.io/netflix-dispatch/security/netflix-dispatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netflix-dispatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dispatch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Netflix/dispatch/tree/main/docs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Netflix/dispatch
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.dispatch.io/mcp
  - status: 401
    url: https://api.dispatch.io/mcp
  - status: 403
    url: https://app.dispatch.io/mcp
  - status: 403
    url: https://support.dispatch.io/mcp
  - status: 200
    url: https://www.dispatch.io/
  - status: 200
    url: https://github.com/Netflix/dispatch
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Dispatch provides a data orchestration platform for wealth and asset managers, enabling seamless integration of client onboarding, account opening, data syncing, and advisor transition workflows. By connecting custodial, advisory, and fintech systems, Dispatch automates data validation, reduces operational friction, and accelerates revenue‑critical processes for financial services firms. The platform is open‑source and self‑hosted, originally developed at Netflix for incident management, and now repurposed for the wealth‑management industry.
image: https://cdn.prod.website-files.com/6a8ddb524fb9b206ac8b8843/6aa302726fe120695fa519f6_OG.jpg
layout: provider
modified: '2026-11-16'
name: Dispatch
nav: Providers
network: true
overview: 'Dispatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Orchestration, Wealth Management, Financial Services, Open Source, and Incident Management.


  Dispatch''s developer surface includes engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dispatch Domain Security
  slug: netflix-dispatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netflix-dispatch
tags:
- Data Orchestration
- Wealth Management
- Financial Services
- Open Source
- Incident Management
website: https://www.dispatch.io/
---
