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
api_count: 1
apis:
- description: GamersPilot provides a web service for Steam users to manage backlogs, get game deals, and plan playtime. Documentation is available at the pricing page.
  name: GamersPilot API
  slug: gamerspilot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gamerspilot-com/plans/gamerspilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gamerspilot-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gamerspilot-com/changelog/gamerspilot-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gamerspilot-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gamerspilot-com/llms/gamerspilot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamerspilot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gamerspilot-com/hosts/gamerspilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gamerspilot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamerspilot-com/vendors/gamerspilot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gamerspilot-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://gamerspilot.com/security
- group: start
  title: ''
  type: Login
  url: https://gamerspilot.com/login
- group: auth
  href: https://artifacts.apis.io/gamerspilot-com/security/gamerspilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamerspilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamerspilot.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://gamerspilot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamerspilot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamerspilot.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://gamerspilot.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://gamerspilot.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://gamerspilot.com/contact
created: '2026-11-09'
description: GamersPilot is a web service that helps Steam users plan and manage their game backlog. It provides tools such as a backlog calculator, daily challenges, game deals, price alerts, and personalized recommendations without requiring an account. The platform aggregates Steam library data to suggest what to play next, offers pricing insights, and includes features like a Steam family sharing planner and system checks.
layout: provider
modified: '2026-11-09'
name: GamersPilot
nav: Providers
network: true
overview: 'GamersPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Steam, Backlog, Planner, and Tools.


  GamersPilot''s developer surface includes changelog, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: GamersPilot Plans Pricing
  plan_count: 2
  slug: gamerspilot-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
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
screenshot: https://apis.io/screenshots/gamerspilot-com/gamerspilot-com-2026-12-08T211345.png
security:
- kind: domain-security
  name: GamersPilot Domain Security
  slug: gamerspilot-com-domain-security
  summary_line: TLSv1.3
slug: gamerspilot-com
tags:
- Gaming
- Steam
- Backlog
- Planner
- Tools
website: https://gamerspilot.com/
---
