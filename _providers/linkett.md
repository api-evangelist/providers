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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/linkett/security/linkett-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkett-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/linkett/llms/linkett-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkett-llms.txt
- group: company
  title: ''
  type: Website
  url: https://linkett.com
- group: company
  title: ''
  type: About
  url: https://linkett.com/about/
- group: commercial
  href: https://artifacts.apis.io/linkett/plans/linkett-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkett-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://linkett.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://linkett.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://linkett.com/contact/
- group: start
  title: ''
  type: Login
  url: https://portal3.linkett.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkett.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkett.com/privacy-policy/
coverage:
  checked: '2026-08-12'
  detail: Linkett sells a WiFi sensor and a hosted reporting dashboard as an end-user product only — its real application host portal3.linkett.com is a Rails customer login that returns 404 for /openapi.json, /api, /graphql and every /.well-known path, and the marketing site's full 300-URL archive history contains no developer, docs or API page at all.
  evidence:
  - status: 200
    url: https://portal3.linkett.com/login
  - status: 404
    url: https://portal3.linkett.com/openapi.json
  - status: 404
    url: https://portal3.linkett.com/graphql
  - status: 404
    url: https://sync3-1.linkett.com/.well-known/agent-card.json
  - status: 202
    url: https://linkett.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Linkett is a digital out-of-home (DOOH) analytics platform for digital signage and retail displays. A proprietary WiFi sensor mounted at the screen passively gathers audience data from nearby smartphones with no app required, and a hosted dashboard reports real-time campaign performance metrics such as impressions, dwell time, frequency and conversion rate, alongside demographic and behavioural insight, giving advertising agencies detailed client reporting and giving advertisers measurement they can tie back to return on ad spend. Linkett is a WestonExpressions Inc. company with offices in Toronto, Ontario and Mountain View, California, says it is used by 100+ digital out-of-home networks, and was surfaced through the 500 Global portfolio. It sells self-serve at $25 and $50 per month plus a one-time $130 hardware fee, with custom integrations offered only on a contact-sales enterprise tier. As of this enrichment pass Linkett publishes no public developer portal, API reference,
  SDK, or machine-readable API specification on any host it controls, and its marketing site is served behind a bot/CAPTCHA challenge that blocks automated retrieval of every path.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linkett.png
layout: provider
modified: '2026-08-12'
name: Linkett
nav: Providers
network: true
overview: 'Linkett is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Digital Signage, Digital Out Of Home, and Analytics.


  Linkett''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Linkett Plans Pricing
  plan_count: 3
  slug: linkett-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkett/linkett-2026-10-11T110502.png
security:
- kind: domain-security
  name: Linkett Domain Security
  slug: linkett-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linkett
tags:
- Company
- Advertising
- Digital Signage
- Digital Out Of Home
- Analytics
- Audience Measurement
- Retail Media
website: https://linkett.com
---
