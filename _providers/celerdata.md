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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time analytical database API for AI agents and applications.
  name: PhoenixAI API
  slug: phoenixai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/celerdata/llms/celerdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celerdata-llms.txt
- group: other
  href: https://artifacts.apis.io/celerdata/hosts/celerdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celerdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/celerdata/vendors/celerdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/celerdata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phoenixdata.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phoenixdata.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.phoenixdata.ai/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starrocks
- group: auth
  href: https://artifacts.apis.io/celerdata/security/celerdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celerdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phoenixdata.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phoenixdata.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.phoenixdata.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.phoenixdata.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.phoenixdata.ai/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://support.phoenixdata.ai/mcp
  - status: 200
    url: https://www.phoenixdata.ai/
  - status: 403
    url: https://equityzen.com/company/celerdata
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Celerdata, now operating as PhoenixAI, provides a real-time analytical database designed for AI agents and applications. The platform offers sub-second query performance on live data streams, supporting both managed cloud and self‑managed deployments. It serves industries such as finance, logistics, manufacturing, healthcare, and energy, delivering embedded analytics, lakehouse capabilities, and flexible pricing plans for various scales of usage.
image: https://cdn.sanity.io/images/h1v014vs/production/17edeb8cf2dda0f6ad27f620279ab1abfd419847-1200x630.png?w=1200&h=630&fit=crop
layout: provider
modified: '2026-10-07'
name: Celerdata
nav: Providers
network: true
overview: 'Celerdata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Analytics, Real-Time, Database, and Cloud.


  Celerdata''s developer surface includes documentation, pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/celerdata/celerdata-2026-11-03T123604.png
security:
- kind: domain-security
  name: Celerdata Domain Security
  slug: celerdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: celerdata
tags:
- Artificial Intelligence
- Analytics
- Real-Time
- Database
- Cloud
website: https://www.phoenixdata.ai/
---
