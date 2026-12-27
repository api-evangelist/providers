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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MoneyChoice provides a platform for smarter money management, offering tools such as forecasting, one‑view dashboards, tax‑books, and card‑rewards.
  name: MoneyChoice API
  slug: moneychoice-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/moneychoice-us/llms/moneychoice-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneychoice-us-llms.txt
- group: other
  href: https://artifacts.apis.io/moneychoice-us/a2a/moneychoice-us-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moneychoice-us-a2a.yml
- group: other
  href: https://artifacts.apis.io/moneychoice-us/hosts/moneychoice-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneychoice-us-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://moneychoice.us/pricing
- group: other
  title: ''
  type: Leadership
  url: https://moneychoice.us/stock-manipulation-checker/TEAM
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moneychoice.us/developers
- group: auth
  href: https://artifacts.apis.io/moneychoice-us/security/moneychoice-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneychoice-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneychoice.us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneychoice.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moneychoice.us/privacy
- group: operate
  title: ''
  type: Support
  url: https://moneychoice.us/contact-form-enhanced
- group: company
  title: ''
  type: Blog
  url: https://moneychoice.us/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://moneychoice.us/forecast
created: '2026-11-19'
description: MoneyChoice provides a platform for smarter money management, offering tools such as forecasting, one‑view dashboards, tax‑books, and card‑rewards. The service aggregates financial data from various sources to help small businesses and individuals grow revenue, reduce costs, and improve cash flow. It emphasizes automated insights, personalized recommendations, and a suite of features aimed at simplifying bookkeeping, tax planning, and financial decision‑making.
layout: provider
modified: '2026-11-19'
name: MoneyChoice
nav: Providers
network: true
overview: 'MoneyChoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Software-as-a-Service, Small Business, Financial Management, and Automation.


  MoneyChoice''s developer surface includes pricing, support, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoneyChoice Domain Security
  slug: moneychoice-us-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moneychoice-us
tags:
- Finance
- Software-as-a-Service
- Small Business
- Financial Management
- Automation
website: https://moneychoice.us/
---
