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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Dovri AI‑powered support desk
  name: Dovri API
  slug: dovri-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dovri-io/plans/dovri-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dovri-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dovri-io/hosts/dovri-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dovri-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dovri-io/vendors/dovri-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dovri-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dovri.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://dovri.io/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dovri.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://dovri.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://dovri.io/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.dovri.io/
- group: auth
  href: https://artifacts.apis.io/dovri-io/security/dovri-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dovri-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dovri.io/
coverage:
  checked: '2026-11-06'
  detail: Provider documentation pages exist but no machine‑readable API contract (OpenAPI, GraphQL, AsyncAPI, gRPC, WSDL) was found.
  evidence:
  - status: 200
    url: https://dovri.io/pricing/
  - status: 200
    url: https://dovri.io/guides/agent-mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dovri provides an AI‑powered support desk that integrates directly into your product’s chat interface. Teams can read conversations within Dovri and reply inside the customer’s chat, enabling seamless assistance without leaving the app. The platform offers free workspace for one app, supports email and Telegram, and includes flat‑rate paid plans for AI answers with no per‑seat charges. It emphasizes privacy, requiring Google sign‑in, and is built by LaserFocused OÜ.
image: https://dovri.io/media/og-dovri.png
layout: provider
modified: '2026-11-05'
name: Dovri
nav: Providers
network: true
overview: 'Dovri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Support, Chat, Software-as-a-Service, and Customer Service.


  Dovri''s developer surface includes support, pricing, engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Dovri Plans Pricing
  plan_count: 4
  slug: dovri-io-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dovri Domain Security
  slug: dovri-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dovri-io
tags:
- Artificial Intelligence
- Support
- Chat
- Software-as-a-Service
- Customer Service
website: https://dovri.io/
---
