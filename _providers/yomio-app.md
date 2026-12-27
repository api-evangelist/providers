---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer documentation for Yomio's receipt scanning and expense tracking API.
  name: Yomio API
  slug: yomio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yomio-app/llms/yomio-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yomio-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/yomio-app/well-known/yomio-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yomio-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/yomio-app/hosts/yomio-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yomio-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/yomio-app/vendors/yomio-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yomio-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yomio.app/en/terms
- group: start
  title: ''
  type: SignUp
  url: https://web.yomio.app/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yomio.app/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://yomio.app/en/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://yomio.app/en/user-guide/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yomio.app/en/developers
- group: company
  title: ''
  type: Blog
  url: https://yomio.app/en/blog
- group: auth
  href: https://artifacts.apis.io/yomio-app/security/yomio-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yomio-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yomio.app/
coverage:
  checked: '2026-11-29'
  detail: Developer docs are served as a Next.js application with no static OpenAPI spec, preventing machine‑readable extraction.
  evidence:
  - status: 200
    url: https://yomio.app/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Yomio is a receipt scanning and item‑level expense tracking app that records every purchase, provides budgets, insights, family sharing, and an AI assistant called Yopilot. It helps users understand spending patterns and make smarter financial decisions.
image: https://yomio.app/og-image.png
layout: provider
modified: '2026-11-28'
name: Yomio
nav: Providers
network: true
overview: 'Yomio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Expense Tracking, Mobile App, AI Assistant, and Receipt-Scanning.


  Yomio''s developer surface includes signup flow, pricing, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 18.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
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
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yomio Domain Security
  slug: yomio-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yomio-app
tags:
- Finance
- Expense Tracking
- Mobile App
- AI Assistant
- Receipt-Scanning
website: https://yomio.app/
---
