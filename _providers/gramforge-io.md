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
- description: GramForge provides AI-powered Telegram chat assistants; the API is documented in the guides section.
  name: GramForge API
  slug: gramforge-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gramforge-io/plans/gramforge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gramforge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gramforge-io/conformance/gramforge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gramforge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gramforge-io/llms/gramforge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gramforge-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gramforge-io/hosts/gramforge-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gramforge-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gramforge.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gramforge.io/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://gramforge.io/guides/
- group: auth
  href: https://artifacts.apis.io/gramforge-io/security/gramforge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gramforge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gramforge.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gramforge.io/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gramforge.io/#how
- group: start
  title: ''
  type: SignUp
  url: https://gramforge.io/#pricing
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 200
    url: https://gramforge.io/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GramForge builds AI-powered Telegram chat assistants for small businesses, allowing them to automate bookings, orders, payments, and client communications without any coding. Users describe their services in plain language, and GramForge generates a functional bot in minutes, supporting multiple languages and integrating with tools via webhooks.
image: https://gramforge.io/og.png
layout: provider
modified: '2026-11-10'
name: GramForge
nav: Providers
network: true
overview: 'GramForge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, Telegram, Chatbots, and Small Business.


  GramForge''s developer surface includes documentation, pricing, getting-started guide, signup flow, and 8 more developer resources.'
plans:
- name: GramForge Plans Pricing
  plan_count: 4
  slug: gramforge-io-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 17.9
      score: 14.3
      weight: 0.15
    base: 22.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gramforge-io/gramforge-io-2026-12-08T213110.png
security:
- kind: domain-security
  name: GramForge Domain Security
  slug: gramforge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gramforge-io
tags:
- Artificial Intelligence
- No-Code
- Telegram
- Chatbots
- Small Business
website: https://gramforge.io/
---
