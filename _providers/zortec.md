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
- group: other
  href: https://artifacts.apis.io/zortec/hosts/zortec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zortec-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zortec/security/zortec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zortec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zortec.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zortec.com/
- group: operate
  title: ''
  type: Support
  url: https://support.zortec.com:8443
- group: docs
  title: ''
  type: Documentation
  url: https://zortec.com/developer-portal
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zortec.com/developer-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://zortec.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://zortec.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://zortec.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://zortec.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://zortec.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zortec.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zortec.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://zortec.com/postman
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://zortec.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Zortec International provides enterprise software solutions focusing on data integration, application modernization, and digital transformation. Their platform offers tools for RAD development, legacy system modernization, and database independence, helping organizations streamline operations and accelerate innovation across various industries.
layout: provider
modified: '2026-10-21'
name: Zortec
nav: Providers
network: true
overview: 'Zortec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Modernization, Enterprise, and Software.


  Zortec''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 2.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zortec/zortec-2026-11-03T150543.png
security:
- kind: domain-security
  name: Zortec Domain Security
  slug: zortec-domain-security
  summary_line: no transport/DNS hardening detected
slug: zortec
tags:
- Company
- Integration
- Modernization
- Enterprise
- Software
website: https://zortec.com/
---
