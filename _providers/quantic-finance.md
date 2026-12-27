---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/quantic-finance/plans/quantic-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantic-finance-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/quantic-finance/cli/quantic-finance-cli.yml
  title: ''
  type: CLI
  url: cli/quantic-finance-cli.yml
- group: operate
  href: https://artifacts.apis.io/quantic-finance/changelog/quantic-finance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quantic-finance-changelog.yml
- group: agent
  href: https://artifacts.apis.io/quantic-finance/llms/quantic-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantic-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/quantic-finance/well-known/quantic-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantic-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantic-finance/hosts/quantic-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantic-finance-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantic.finance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantic.finance/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://quantic.finance/pricing
- group: start
  title: ''
  type: Login
  url: https://quantic.finance/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://quantic.finance/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://quantic.finance/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Quantic
- group: auth
  href: https://artifacts.apis.io/quantic-finance/security/quantic-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantic-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantic.finance/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://quantic.finance/mcp
  - status: 200
    url: https://quantic.finance/
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Quantic provides a dividend portfolio tracker with AI-driven insights, radar, and forecasting tools. Users can import broker data, monitor live prices, set target alerts, and project financial freedom. The platform offers free core features and a paid Pro tier with advanced limits and community tools.
image: https://quantic.finance/images/og-default.png
layout: provider
modified: '2026-11-22'
name: Quantic
nav: Providers
network: true
overview: 'Quantic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Dividends, Portfolio, and Artificial Intelligence.


  Quantic''s developer surface includes CLI, changelog, pricing, API reference, and 11 more developer resources.'
plans:
- name: Quantic Plans Pricing
  plan_count: 2
  slug: quantic-finance-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 21.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantic Domain Security
  slug: quantic-finance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quantic-finance
tags:
- Finance
- Investment
- Dividends
- Portfolio
- Artificial Intelligence
website: https://quantic.finance/
---
