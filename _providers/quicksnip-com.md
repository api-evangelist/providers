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
- description: API for QuickSnip screen‑recording service.
  name: QuickSnip API
  slug: quicksnip-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quicksnip-com/plans/quicksnip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quicksnip-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quicksnip-com/changelog/quicksnip-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quicksnip-com-changelog.yml
- group: other
  href: https://artifacts.apis.io/quicksnip-com/hosts/quicksnip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quicksnip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quicksnip-com/vendors/quicksnip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quicksnip-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quicksnip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quicksnip.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://quicksnip.com/pricing
- group: start
  title: ''
  type: Login
  url: https://quicksnip.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://quicksnip.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quicksnip.com/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://quicksnip.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://quicksnip.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://quicksnip.com/docs/installation
- group: auth
  href: https://artifacts.apis.io/quicksnip-com/security/quicksnip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quicksnip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quicksnip.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://quicksnip.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: QuickSnip is a screen‑recording and screenshot SaaS that offers 4K recordings, AI‑generated transcriptions, and instant share links. It provides both cloud‑based quick mode and local studio mode, targeting product teams, support, sales, and developers. The service emphasizes privacy‑by‑default, affordable pricing starting at $5/month, and a generous free tier.
image: https://quicksnip.com/opengraph-image-pwu6ef?11d4c887099456a4
layout: provider
modified: '2026-11-22'
name: QuickSnip
nav: Providers
network: true
overview: 'QuickSnip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Screen Recording, Video, AI Transcriptions, and Collaboration.


  QuickSnip''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: QuickSnip Plans Pricing
  plan_count: 3
  slug: quicksnip-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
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
  name: QuickSnip Domain Security
  slug: quicksnip-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quicksnip-com
tags:
- Software-as-a-Service
- Screen Recording
- Video
- AI Transcriptions
- Collaboration
website: https://quicksnip.com/
---
