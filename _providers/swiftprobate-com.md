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
    agent_card: flavored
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/swiftprobate-com/llms/swiftprobate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftprobate-com-llms.txt
- group: other
  href: https://artifacts.apis.io/swiftprobate-com/a2a/swiftprobate-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swiftprobate-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/swiftprobate-com/well-known/swiftprobate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiftprobate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/swiftprobate-com/hosts/swiftprobate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiftprobate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiftprobate-com/vendors/swiftprobate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiftprobate-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.swiftprobate.com/login
- group: auth
  href: https://artifacts.apis.io/swiftprobate-com/security/swiftprobate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftprobate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swiftprobate.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.swiftprobate.com/api/mcp/estate
- group: start
  title: ''
  type: GettingStarted
  url: https://www.swiftprobate.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.swiftprobate.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swiftprobate.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swiftprobate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiftprobate.com/privacy
coverage:
  checked: '2026-11-25'
  detail: The provider's API reference page is a JavaScript‑rendered SPA with no accessible OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files.
  evidence:
  - status: 200
    url: https://www.swiftprobate.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SwiftProbate provides probate task management software that helps executors and families navigate the estate settlement process. It offers personalized, state‑specific task lists, deadline tracking, court form assistance, asset discovery prompts, and an AI assistant named Grace. Users can manage assets, track deadlines, and access guided help for probate forms, with paid plans adding advanced form assistance.
image: https://www.swiftprobate.com/og-image.png
layout: provider
modified: '2026-11-25'
name: SwiftProbate
nav: Providers
network: true
overview: 'SwiftProbate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Probate, Estate, Software, Task Management, and Artificial Intelligence.


  SwiftProbate''s developer surface includes API reference, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwiftProbate Domain Security
  slug: swiftprobate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftprobate-com
tags:
- Probate
- Estate
- Software
- Task Management
- Artificial Intelligence
website: https://www.swiftprobate.com/
---
