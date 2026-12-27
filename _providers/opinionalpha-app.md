---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/opinionalpha-app/plans/opinionalpha-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opinionalpha-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/opinionalpha-app/llms/opinionalpha-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opinionalpha-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/opinionalpha-app/well-known/opinionalpha-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opinionalpha-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/opinionalpha-app/hosts/opinionalpha-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opinionalpha-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/opinionalpha-app/vendors/opinionalpha-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opinionalpha-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opinionalpha.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opinionalpha.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://opinionalpha.app/pricing
- group: start
  title: ''
  type: Login
  url: https://opinionalpha.app/auth/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://opinionalpha.app/stocks/TEAM
- group: company
  title: ''
  type: Blog
  url: https://opinionalpha.app/blog
- group: auth
  href: https://artifacts.apis.io/opinionalpha-app/security/opinionalpha-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opinionalpha-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opinionalpha.app/
created: '2026-11-20'
description: Opinion Alpha is a finance influencer analytics platform that aggregates stock calls from finance influencers across videos and social media, links each call to its source, and tracks performance against market outcomes. Users can view leaderboards, influencer profiles, and detailed opinion histories, helping investors assess influencer track records and discover actionable stock ideas. The service offers free accounts, premium features, and real-time data on influencer activity and stock performance.
image: https://opinionalpha.app/landing-image?v=1
layout: provider
modified: '2026-11-20'
name: Opinion Alpha
nav: Providers
network: true
overview: 'Opinion Alpha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Influencer, Analytics, Stocks, and Platform.


  Opinion Alpha''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Opinion Alpha Plans Pricing
  plan_count: 1
  slug: opinionalpha-app-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opinion Alpha Domain Security
  slug: opinionalpha-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opinionalpha-app
tags:
- Finance
- Influencer
- Analytics
- Stocks
- Platform
website: https://opinionalpha.app/
---
