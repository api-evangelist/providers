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
- description: AI store manager API for Amazon sellers, providing automated insights, reimbursement detection, and profit analytics.
  name: Limonene API
  slug: limonene-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/limonene-app/plans/limonene-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limonene-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/limonene-app/llms/limonene-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limonene-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/limonene-app/well-known/limonene-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limonene-app-security.txt
- group: agent
  href: https://artifacts.apis.io/limonene-app/well-known/limonene-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limonene-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/limonene-app/hosts/limonene-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limonene-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limonene.app/terms
- group: operate
  title: ''
  type: Support
  url: https://limonene.app/support
- group: auth
  title: ''
  type: Security
  url: https://limonene.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limonene.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://limonene.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limonene-app
- group: company
  title: ''
  type: Blog
  url: https://limonene.app/blog
- group: auth
  href: https://artifacts.apis.io/limonene-app/security/limonene-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limonene-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limonene-app/security/limonene-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limonene-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limonene.app/
coverage:
  checked: '2026-11-17'
  detail: Docs are only available via a JavaScript‑rendered portal with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://limonene.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: 'AI store manager for Amazon sellers worldwide, in English, Arabic and 8 more languages. Connect free and see what Amazon owes you: reimbursements, stranded inventory, stockouts, Buy Box and real profit, in one calm report every morning. Limonene provides automated insights, reimbursement detection, and profit analytics, helping sellers maximize revenue and reduce losses across multiple markets.'
image: https://limonene.app/og-card.svg
layout: provider
modified: '2026-11-17'
name: Limonene
nav: Providers
network: true
overview: 'Limonene is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Artificial Intelligence, Finance, Amazon, and Software-as-a-Service.


  Limonene''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Limonene Plans Pricing
  plan_count: 3
  slug: limonene-app-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limonene-app/limonene-app-2026-12-08T224739.png
security:
- kind: domain-security
  name: Limonene Domain Security
  slug: limonene-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Limonene Vulnerability Disclosure
  slug: limonene-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: limonene-app
tags:
- E-Commerce
- Artificial Intelligence
- Finance
- Amazon
- Software-as-a-Service
website: https://limonene.app/
---
