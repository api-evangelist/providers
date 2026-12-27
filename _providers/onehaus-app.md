---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: OneHaus provides a shared home management platform with tasks, calendar, shopping lists, inventory, contacts, AI chat and more. The documentation at https://onehaus.app/docs describes the available en
  name: OneHaus API
  slug: onehaus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/onehaus-app/plans/onehaus-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onehaus-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/onehaus-app/llms/onehaus-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onehaus-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/onehaus-app/well-known/onehaus-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onehaus-app-security.txt
- group: agent
  href: https://artifacts.apis.io/onehaus-app/well-known/onehaus-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onehaus-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/onehaus-app/hosts/onehaus-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onehaus-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/onehaus-app/vendors/onehaus-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onehaus-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onehaus.app/terms
- group: operate
  title: ''
  type: Support
  url: https://onehaus.app/support
- group: auth
  title: ''
  type: Security
  url: https://onehaus.app/security
- group: operate
  title: ''
  type: Roadmap
  url: https://onehaus.app/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onehaus.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://onehaus.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://onehaus.app/docs
- group: company
  title: ''
  type: Blog
  url: https://onehaus.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://onehaus.app/blog/mot-and-car-tax-reminders-uk
- group: auth
  href: https://artifacts.apis.io/onehaus-app/security/onehaus-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onehaus-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onehaus-app/security/onehaus-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onehaus-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onehaus.app/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are JavaScript-rendered single-page apps, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://onehaus.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OneHaus is a shared home management app that consolidates chores, cleaning rotas, calendars, shopping lists, and home administration into a single platform. It offers a free 30‑day trial and aims to simplify household coordination across all family members.
image: https://onehaus.app/og/index.png
layout: provider
modified: '2026-11-19'
name: OneHaus
nav: Providers
network: true
overview: 'OneHaus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Homes, Productivity, Family, Organization, and App.


  OneHaus'' developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: OneHaus Plans Pricing
  plan_count: 2
  slug: onehaus-app-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneHaus Domain Security
  slug: onehaus-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OneHaus Vulnerability Disclosure
  slug: onehaus-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onehaus-app
tags:
- Homes
- Productivity
- Family
- Organization
- App
website: https://onehaus.app/
---
