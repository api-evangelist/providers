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
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: LeanTrading API
  slug: leantrading-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/leantrading-io/plans/leantrading-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leantrading-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leantrading-io/well-known/leantrading-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leantrading-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leantrading-io/hosts/leantrading-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leantrading-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/leantrading-io/vendors/leantrading-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leantrading-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leantrading.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leantrading.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://leantrading.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://leantrading.io/media/videos/introduction-leantrading-en.mp4
- group: start
  title: ''
  type: Login
  url: https://leantrading.io/login
- group: company
  title: ''
  type: Blog
  url: https://leantrading.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeanTrading
- group: auth
  href: https://artifacts.apis.io/leantrading-io/security/leantrading-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leantrading-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leantrading.io/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.leantrading.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeanTrading provides a systematic trading workspace that lets users design, test, and run algorithmic strategies. It offers validation tools, analytics, optional mentoring, and integrates TradingView webhooks for automated execution and trade journaling. The platform focuses on education over signals, delivering tools for systematic traders to build, backtest, and monitor strategies in a secure, cloud‑based environment.
image: https://leantrading.io/logo.png
layout: provider
modified: '2026-11-15'
name: LeanTrading
nav: Providers
network: true
overview: 'LeanTrading is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Automation, Webhook, Education, and Analytics.


  LeanTrading''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: LeanTrading Plans Pricing
  plan_count: 4
  slug: leantrading-io-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leantrading-io/leantrading-io-2026-12-08T224208.png
security:
- kind: domain-security
  name: LeanTrading Domain Security
  slug: leantrading-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leantrading-io
tags:
- Trading
- Automation
- Webhook
- Education
- Analytics
website: https://leantrading.io/
---
