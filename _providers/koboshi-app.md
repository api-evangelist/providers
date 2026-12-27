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
api_count: 1
apis:
- description: Koboshi provides a free multilingual vocabulary learning API as described on its pricing page.
  name: Koboshi API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/koboshi-app/plans/koboshi-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koboshi-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/koboshi-app/changelog/koboshi-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koboshi-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/koboshi-app/llms/koboshi-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koboshi-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/koboshi-app/well-known/koboshi-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koboshi-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/koboshi-app/hosts/koboshi-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koboshi-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/koboshi-app/vendors/koboshi-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koboshi-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koboshi.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koboshi.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://koboshi.app/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://koboshi.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://koboshi.app/blog
- group: auth
  href: https://artifacts.apis.io/koboshi-app/security/koboshi-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koboshi-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koboshi.app/
coverage:
  checked: '2026-11-13'
  detail: Pricing page describes a free API but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://koboshi.app/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Koboshi is a multilingual vocabulary memory app that helps users capture, understand, and retain words they encounter across various sources such as ChatGPT, Duolingo, screenshots, and text. By automatically creating language‑specific cards with meanings, examples, and pronunciation, Koboshi ensures words are reviewed at optimal intervals to stick in memory. The platform supports 23 languages, offers a free beta plan with no credit card required, and integrates with AI tools like Claude and ChatGPT to save words directly from conversations.
image: https://koboshi.app/og-default.png
layout: provider
modified: '2026-11-13'
name: Koboshi
nav: Providers
network: true
overview: 'Koboshi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Vocabulary, Multilingual, AI Integration, and Free Beta.


  Koboshi''s developer surface includes changelog, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Koboshi Plans Pricing
  plan_count: 1
  slug: koboshi-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koboshi-app/koboshi-app-2026-12-08T223159.png
security:
- kind: domain-security
  name: Koboshi Domain Security
  slug: koboshi-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koboshi-app
tags:
- Language Learning
- Vocabulary
- Multilingual
- AI Integration
- Free Beta
- Company
website: https://koboshi.app/
---
