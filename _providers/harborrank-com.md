---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: HarborRank provides an SEO tool that leverages AI assistants to explain why pages aren't ranking, offering keyword research and site audits.
  name: HarborRank API
  slug: harborrank-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/harborrank-com/plans/harborrank-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harborrank-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/harborrank-com/well-known/harborrank-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harborrank-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harborrank-com/hosts/harborrank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harborrank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/harborrank-com/vendors/harborrank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harborrank-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harborrank.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harborrank.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://harborrank.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.harborrank.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://harborrank.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://harborrank.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://harborrank.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/harborrank-com/security/harborrank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harborrank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harborrank.com/
coverage:
  checked: '2026-11-11'
  detail: Docs page loads JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://harborrank.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: HarborRank provides an SEO tool that leverages AI assistants like Claude, ChatGPT, and Cursor to explain why web pages aren't ranking. It connects to Google Search Console data, live Google results, and a site crawler, offering insights and keyword research. Plans start at $29/month, with features such as competitor analysis, backlink tracking, and credit‑based usage for data queries.
image: https://harborrank.com/social-card-free.png
layout: provider
modified: '2026-11-10'
name: HarborRank
nav: Providers
network: true
overview: 'HarborRank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Analytics, and Software-as-a-Service.


  HarborRank''s developer surface includes pricing, documentation, changelog, getting-started guide, and 9 more developer resources.'
plans:
- name: HarborRank Plans Pricing
  plan_count: 3
  slug: harborrank-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 24.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harborrank-com/harborrank-com-2026-12-08T213917.png
security:
- kind: domain-security
  name: HarborRank Domain Security
  slug: harborrank-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: harborrank-com
tags:
- SEO
- Artificial Intelligence
- Marketing
- Analytics
- Software-as-a-Service
website: https://harborrank.com/
---
