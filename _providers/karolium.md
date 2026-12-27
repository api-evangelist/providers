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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/karolium/hosts/karolium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karolium-hosts.yml
- group: auth
  href: https://artifacts.apis.io/karolium/security/karolium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karolium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karolium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://karolium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://karolium.com/
- group: docs
  title: ''
  type: APIReference
  url: https://karolium.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://karolium.com/contact-us/
- group: operate
  title: ''
  type: Support
  url: https://karolium.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://karolium.com/thought-leadership/
- group: commercial
  title: ''
  type: Pricing
  url: https://karolium.com/
- group: start
  title: ''
  type: SignUp
  url: https://karolium.com/request-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karolium.com/privacy-policy/
created: '2026-10-21'
description: UCBOS, operating under the brand Karolium, provides a zero‑code enterprise AI platform that enables businesses to integrate, orchestrate, and compose applications without writing code. The platform offers iPaaS, oPaaS, aPaaS, and AIPaaS capabilities, including supplier collaboration, procurement control tower, contract manufacturing, and predictive analytics such as lead‑time prediction and demand forecasting. It targets enterprises seeking rapid digital transformation, operational intelligence, and reduced technical debt.
image: https://karolium.com/wp-content/uploads/2026/04/hp5-1.webp
layout: provider
modified: '2026-10-21'
name: UCBOS
nav: Providers
network: true
overview: 'UCBOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Integration, and No-Code.


  UCBOS''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 5 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karolium/karolium-2026-11-03T134324.png
security:
- kind: domain-security
  name: UCBOS Domain Security
  slug: karolium-domain-security
  summary_line: TLSv1.3 · DMARC
slug: karolium
tags:
- Company
- Artificial Intelligence
- Enterprise
- Integration
- No-Code
website: https://karolium.com/
---
