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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: OpenReplay Agentic Access
  operation_count: 13
  slug: openreplay-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Retrieve live Assist sessions (Enterprise Edition only).
  name: OpenReplay Assist API
  slug: openreplay-assist-api
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Retrieve events captured within a recorded session.
  name: OpenReplay Events API
  slug: openreplay-events-api
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Manage background jobs such as user-deletion tasks.
  name: OpenReplay Jobs API
  slug: openreplay-jobs-api
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Create and retrieve projects.
  name: OpenReplay Projects API
  slug: openreplay-projects-api
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Retrieve recorded sessions for a given user.
  name: OpenReplay Sessions API
  slug: openreplay-sessions-api
- baseURL: https://api.openreplay.com/v2
  baseurl_source: declared
  description: Search, retrieve, and delete users and their associated data.
  name: OpenReplay Users API
  slug: openreplay-users-api
artifact_total: 20
collections:
- collection_type: open
  name: OpenReplay Assist API
  slug: open-openreplay-assist-api
- collection_type: open
  name: OpenReplay Assist Events API
  slug: open-openreplay-events-api
- collection_type: open
  name: OpenReplay Assist Jobs API
  slug: open-openreplay-jobs-api
- collection_type: open
  name: OpenReplay Assist Projects API
  slug: open-openreplay-projects-api
- collection_type: open
  name: OpenReplay Assist Sessions API
  slug: open-openreplay-sessions-api
- collection_type: open
  name: OpenReplay Assist Users API
  slug: open-openreplay-users-api
- collection_type: open
  name: OpenReplay API
  slug: open-openreplay
common:
- group: commercial
  href: https://artifacts.apis.io/openreplay/plans/openreplay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openreplay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openreplay/rate-limits/openreplay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openreplay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openreplay/finops/openreplay-finops.yml
  title: ''
  type: FinOps
  url: finops/openreplay-finops.yml
- group: agent
  href: https://artifacts.apis.io/openreplay/agentic-access/openreplay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openreplay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openreplay/security/openreplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openreplay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openreplay/authentication/openreplay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openreplay-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openreplay
- group: company
  title: ''
  type: Website
  url: https://openreplay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openreplay.com
- group: company
  title: ''
  type: Blog
  url: https://blog.openreplay.com
- group: commercial
  title: ''
  type: Pricing
  url: https://openreplay.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/openreplay/openreplay
- group: start
  title: ''
  type: Login
  url: https://app.openreplay.com
- group: start
  title: ''
  type: Signup
  url: https://app.openreplay.com/signup
- group: other
  title: ''
  type: SelfHosting
  url: https://docs.openreplay.com/deployment
- group: operate
  title: ''
  type: Support
  url: https://openreplay.com/support
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.openreplay.com/llms.txt
created: '2026-03-26'
description: OpenReplay is an open source session replay and product analytics platform that helps developers debug web applications by recording and replaying user sessions, tracking errors, and monitoring performance.
finops:
- has_sources: false
  method: generated
  name: OpenReplay Finops
  primary_unit: request
  service_category: API
  slug: openreplay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openreplay.png
layout: provider
modified: '2026-05-19'
name: OpenReplay
nav: Providers
network: true
overview: 'OpenReplay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assist API, Events API, Jobs API, and 3 more. Tagged areas include Debugging, Error Tracking, Open Source, Performance Monitoring, and Session Replay.


  The OpenReplay catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenReplay''s developer surface includes authentication, documentation, engineering blog, pricing, GitHub presence, signup flow, support, and 10 more developer resources.'
plans:
- name: OpenReplay Plans Pricing
  plan_count: 3
  slug: openreplay-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: OpenReplay Rate Limits
  slug: openreplay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: OpenReplay API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: openreplay-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openreplay/openreplay-2026-06-20T191026.png
security:
- kind: authentication
  name: OpenReplay Authentication
  slug: openreplay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenReplay Domain Security
  slug: openreplay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openreplay
tags:
- Debugging
- Error Tracking
- Open Source
- Performance Monitoring
- Session Replay
- User Behavior
website: https://openreplay.com
---
