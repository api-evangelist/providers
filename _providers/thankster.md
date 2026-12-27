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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://help.thankster.com/
- group: start
  title: ''
  type: Login
  url: https://app.thankster.com/login
- group: commercial
  href: https://artifacts.apis.io/thankster/plans/thankster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thankster-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thankster/changelog/thankster-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thankster-changelog.yml
- group: agent
  href: https://artifacts.apis.io/thankster/llms/thankster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thankster-llms.txt
- group: agent
  href: https://artifacts.apis.io/thankster/well-known/thankster-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thankster-well-known.yml
- group: other
  href: https://artifacts.apis.io/thankster/hosts/thankster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thankster-hosts.yml
- group: auth
  href: https://artifacts.apis.io/thankster/security/thankster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thankster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thankster.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thankster.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://thankster.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://thankster.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://thankster.com/docs/how-long-does-it-take-my-cards-to-arrive/
- group: company
  title: ''
  type: Blog
  url: https://thankster.com/posts/
- group: commercial
  title: ''
  type: Pricing
  url: https://thankster.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thankster.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thankster.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: API documentation page renders HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://thankster.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Thankster provides an automated handwritten card and letter service, enabling businesses to send personalized, hand‑written communications at scale. Their platform integrates with popular tools like Zapier and offers a public API for creating, customizing, and managing card orders, supporting use cases across e‑commerce, real‑estate, insurance, and nonprofit sectors. The service includes pricing plans, credit packs, and a knowledge base for developers.
image: https://thankster.com/wp-content/uploads/2025/12/thankster-logo-500-x-250.jpg
layout: provider
modified: '2026-11-16'
name: Thankster
nav: Providers
network: true
overview: 'Thankster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Handwritten Cards, Direct Mail, B2B, Automation, and Integration.


  Thankster''s developer surface includes support, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Thankster Plans Pricing
  plan_count: 4
  slug: thankster-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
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
  name: Thankster Domain Security
  slug: thankster-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thankster
tags:
- Handwritten Cards
- Direct Mail
- B2B
- Automation
- Integration
- CRM
- Marketing
website: https://thankster.com/
---
