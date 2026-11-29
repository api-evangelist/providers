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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/investboard-com/plans/investboard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/investboard-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/investboard-com/llms/investboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investboard-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investboard-com-security.txt
- group: auth
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investboard-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investboard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/investboard-com/hosts/investboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investboard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/investboard-com/vendors/investboard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/investboard-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://investboard.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://investboard.com/press
- group: start
  title: ''
  type: Login
  url: https://investboard.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/investboard
- group: company
  title: ''
  type: Blog
  url: https://investboard.com/de/wissen/blog
- group: auth
  href: https://artifacts.apis.io/investboard-com/security/investboard-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/investboard-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investboard-com/security/investboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://investboard.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://investboard.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://investboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://investboard.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://investboard.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://investboard.com/mcp
  - status: 401
    url: https://app.investboard.com/mcp
  - status: 200
    url: https://investboard.com/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Investboard provides AI‑enhanced portfolio analysis and reporting tools for self‑directed investors. The platform offers read‑only portfolio data ingestion, AI‑driven insights, customizable portfolio building, and a suite of products including a premium subscription, AI toolkit, and open‑source resources. It runs on AWS in Frankfurt with Supabase for data storage, emphasizing security and privacy.
image: https://investboard.com/opengraph-image-rakxaa?5c60889fbcd55509
layout: provider
modified: '2026-11-12'
name: Investboard
nav: Providers
network: true
overview: 'Investboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Portfolio, Finance, and Investment.


  Investboard''s developer surface includes engineering blog, documentation, pricing, and 17 more developer resources.'
plans:
- name: Investboard Plans Pricing
  plan_count: 2
  slug: investboard-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 21.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.9
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Investboard Domain Security
  slug: investboard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Investboard Vulnerability Disclosure
  slug: investboard-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: investboard-com
tags:
- Company
- Artificial Intelligence
- Portfolio
- Finance
- Investment
website: https://investboard.com/
---
