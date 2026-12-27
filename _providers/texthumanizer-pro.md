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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at Humanizer PRO documentation site.
  name: Humanizer PRO API
  slug: humanizer-pro-api
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://x.com/i/jf/onboarding/web?mode=login&redirect_after_login=%2Fen
- group: commercial
  href: https://artifacts.apis.io/texthumanizer-pro/plans/texthumanizer-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/texthumanizer-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/texthumanizer-pro/llms/texthumanizer-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/texthumanizer-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/texthumanizer-pro/well-known/texthumanizer-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/texthumanizer-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/texthumanizer-pro/hosts/texthumanizer-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/texthumanizer-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/texthumanizer-pro/vendors/texthumanizer-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/texthumanizer-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://texthumanizer.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://texthumanizer.pro/privacy
- group: start
  title: ''
  type: Login
  url: https://texthumanizer.pro/signin
- group: company
  title: ''
  type: Blog
  url: https://texthumanizer.pro/blog
- group: auth
  href: https://artifacts.apis.io/texthumanizer-pro/security/texthumanizer-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texthumanizer-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://texthumanizer.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://texthumanizer.pro/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://texthumanizer.pro/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://texthumanizer.pro/mcp
  - status: 200
    url: https://texthumanizer.pro/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Humanizer PRO offers an AI‑assisted content humanization platform that rewrites AI‑generated drafts into natural, human‑like text. It provides free and paid plans with modes such as Stealth, Academic, and SEO, optional AI‑score review, and integrations with ChatGPT, Claude, Gemini, Zapier, and more. The service targets SEO professionals, content marketers, and anyone needing to make AI output appear more authentic.
image: https://texthumanizer.pro/og-image.png
layout: provider
modified: '2026-11-25'
name: Humanizer PRO
nav: Providers
network: true
overview: 'Humanizer PRO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content, Humanization, and SEO.


  Humanizer PRO''s developer surface includes getting-started guide, engineering blog, documentation, pricing, and 10 more developer resources.'
plans:
- name: Humanizer PRO Plans Pricing
  plan_count: 5
  slug: texthumanizer-pro-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.28
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance: null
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
  name: Humanizer PRO Domain Security
  slug: texthumanizer-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: texthumanizer-pro
tags:
- Company
- Artificial Intelligence
- Content
- Humanization
- SEO
website: https://texthumanizer.pro/
---
