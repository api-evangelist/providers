---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Khanflow AI planner, documented at https://khanflow.com/docs
  name: Khanflow API
  slug: api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/khanflow-com/conventions/khanflow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/khanflow-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/khanflow-com/authentication/khanflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/khanflow-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/khanflow-com/conformance/khanflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/khanflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/khanflow-com/llms/khanflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khanflow-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/khanflow-com/well-known/khanflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khanflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/khanflow-com/hosts/khanflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/khanflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/khanflow-com/vendors/khanflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/khanflow-com-vendors.yml
- group: other
  title: ''
  type: Coverage
  url: https://khanflow.com/docs
- group: auth
  href: https://artifacts.apis.io/khanflow-com/security/khanflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khanflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khanflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://khanflow.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://khanflow.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://khanflow.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://khanflow.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khanflow.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khanflow.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.khanflow.com/api/mcp
  - status: 200
    url: https://khanflow.com/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Khanflow is an AI‑powered planner and calendar assistant that helps users schedule, prioritize, and manage their time across iPhone, Apple Watch, and other calendars. It uses natural‑language interaction to find open slots, suggest meeting times, and automate booking, integrating with services like Google Calendar, Outlook, and AI models such as Claude and ChatGPT. The platform offers a free trial and subscription plans via the App Store.
image: https://khanflow.com/opengraph-image?b05e5295fb807910
layout: provider
modified: '2026-11-13'
name: Khanflow
nav: Providers
network: true
overview: 'Khanflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Calendar, Planner, and Productivity.


  Khanflow''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khanflow-com/khanflow-com-2026-12-08T222728.png
security:
- kind: authentication
  name: Khanflow Authentication
  slug: khanflow-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Khanflow Domain Security
  slug: khanflow-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: khanflow-com
tags:
- Company
- Artificial Intelligence
- Calendar
- Planner
- Productivity
- iOS
website: https://khanflow.com/
---
