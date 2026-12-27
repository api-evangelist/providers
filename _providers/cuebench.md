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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://cuebench.dev/security
- group: design
  href: https://artifacts.apis.io/cuebench/lifecycle/cuebench-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuebench-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/cuebench/hosts/cuebench-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuebench-hosts.yml
- group: other
  href: https://artifacts.apis.io/cuebench/vendors/cuebench-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuebench-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://cuebench.dev
- group: auth
  href: https://artifacts.apis.io/cuebench/security/cuebench-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cuebench-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cuebench/security/cuebench-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cuebench-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cuebench/security/cuebench-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuebench-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuebench.dev/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuebench.dev/terms.html
- group: auth
  title: ''
  type: Security
  url: https://cuebench.dev/security.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cuebench.dev
- group: company
  title: ''
  type: Careers
  url: https://cuebench.dev/hiring.html
- group: other
  title: ''
  type: Leaderboards
  url: https://cuebench.dev/leaderboards.html
- group: start
  title: ''
  type: Demo
  url: https://cuebench.dev/demo.html
created: '2026-12-14'
description: Cuebench (Cuebench, Inc.) is a Y Combinator-backed AI company that builds reinforcement-learning (RL) environments for scientific discovery, scientific reasoning and inference/performance engineering. Its environments target tasks where frontier models still fail most of the time, such as experiment design and reconstructing hidden physical systems from a limited measurement budget, and it publishes model leaderboards on its site. No public developer API is advertised on cuebench.dev.
image: https://cuebench.dev/assets/cuebench-logo.png
layout: provider
modified: '2026-12-14'
name: Cuebench
nav: Providers
network: true
overview: Cuebench is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, RL Environments, and Benchmarks.
plans:
- name: Cuebench Plans Pricing
  plan_count: 0
  slug: cuebench-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Cuebench Rate Limits
  slug: cuebench-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cuebench Domain Security
  slug: cuebench-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cuebench Vulnerability Disclosure
  slug: cuebench-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cuebench Trust Center
  slug: cuebench-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: cuebench
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- RL Environments
- Benchmarks
- Scientific Discovery
- Y Combinator
website: https://cuebench.dev
---
