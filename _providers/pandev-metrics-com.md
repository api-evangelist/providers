---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for PanDev Metrics platform
  name: PanDev Metrics API
  slug: pandev-metrics-api
- description: 'PanDev Metrics API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PanDev Metrics API
  slug: pandev-metrics-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/pandev-metrics-com/plans/pandev-metrics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pandev-metrics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pandev-metrics-com/rules/pandev-metrics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pandev-metrics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pandev-metrics-com/vocabulary/pandev-metrics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pandev-metrics-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/pandev-metrics-com/cli/pandev-metrics-com-cli.yml
  title: ''
  type: CLI
  url: cli/pandev-metrics-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/pandev-metrics-com/changelog/pandev-metrics-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pandev-metrics-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pandev-metrics-com/authentication/pandev-metrics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pandev-metrics-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pandev-metrics-com/conformance/pandev-metrics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pandev-metrics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pandev-metrics-com/llms/pandev-metrics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pandev-metrics-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pandev-metrics-com/hosts/pandev-metrics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pandev-metrics-com-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.pandev-metrics.com/
- group: auth
  href: https://artifacts.apis.io/pandev-metrics-com/security/pandev-metrics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandev-metrics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pandev-metrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pandev-metrics.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pandev-metrics.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pandev-metrics.com/book
- group: company
  title: ''
  type: Blog
  url: https://pandev-metrics.com/docs/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pandev-metrics.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pandev-metrics.com/public-offer.html
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://pandev-metrics.com/docs/product/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PanDev Metrics provides an AI‑driven engineering intelligence platform that measures, predicts, and accelerates software development. It offers B2B solutions, a personal CLI, and extensive documentation to help teams ship with confidence. The platform integrates with popular tools, supports on‑prem LDAP, IDE plugins, and offers a free developer profile with gamification, stats, and portfolio features. Founded by Artur Pan and Madiyar Bakbergenov, PanDev Metrics is trusted by startups and enterprises alike.
image: https://pandev-metrics.com/og/home.png
layout: provider
modified: '2026-11-20'
name: PanDev Metrics
nav: Providers
network: true
overview: 'PanDev Metrics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Metrics, and Platform.


  The PanDev Metrics catalog on APIs.io includes 1 Spectral governance ruleset.


  PanDev Metrics'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: PanDev Metrics Plans Pricing
  plan_count: 7
  slug: pandev-metrics-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: PanDev Metrics API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: pandev-metrics-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
security:
- kind: authentication
  name: PanDev Metrics Authentication
  slug: pandev-metrics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PanDev Metrics Domain Security
  slug: pandev-metrics-com-domain-security
  summary_line: TLSv1.3
slug: pandev-metrics-com
tags:
- Company
- Artificial Intelligence
- Engineering
- Metrics
- Platform
- B2B
website: https://pandev-metrics.com/
---
