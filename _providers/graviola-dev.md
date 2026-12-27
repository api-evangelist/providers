---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Graviola platform providing search and outreach capabilities
  name: Graviola API
  slug: graviola-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/graviola-dev/plans/graviola-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graviola-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/graviola-dev/authentication/graviola-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graviola-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/graviola-dev/conformance/graviola-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graviola-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graviola-dev/llms/graviola-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graviola-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/graviola-dev/well-known/graviola-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graviola-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/graviola-dev/hosts/graviola-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/graviola-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/graviola-dev/vendors/graviola-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/graviola-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.graviola.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://graviola.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/graviola-dev/security/graviola-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graviola-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graviola.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://graviola.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.graviola.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graviola.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://graviola.dev/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.graviola.dev/v1/openapi.json
  - status: null
    url: https://app.graviola.dev/mcp
  - status: 401
    url: https://graviola.dev/api/mcp
  - status: 401
    url: https://api.graviola.dev/api/mcp
  - status: 401
    url: https://data.graviola.dev/api/mcp
  - status: 200
    url: https://graviola.dev/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Graviola provides AI‑assisted people search and email outreach for teams building recruiting workflows. Users can search professional profiles, shortlist candidates, and automate personalized email sequences. The platform offers a free tier with limited daily searches and paid plans that include higher search limits, mailbox integration, and API access for developers to embed search and outreach capabilities into their own applications.
image: https://graviola.dev/graviola-social.png
layout: provider
modified: '2026-12-24'
name: Graviola
nav: Providers
network: true
overview: 'Graviola is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Search, and Outreach.


  Graviola''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 10 more developer resources.'
plans:
- name: Graviola Plans Pricing
  plan_count: 4
  slug: graviola-dev-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 25.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Graviola Authentication
  slug: graviola-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Graviola Domain Security
  slug: graviola-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graviola-dev
tags:
- Company
- Artificial Intelligence
- Recruiting
- Search
- Outreach
website: https://graviola.dev/
---
