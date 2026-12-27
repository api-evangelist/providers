---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: commercial
  href: https://artifacts.apis.io/riviera/plans/riviera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riviera-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/riviera/hosts/riviera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riviera-hosts.yml
- group: auth
  href: https://artifacts.apis.io/riviera/security/riviera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riviera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withriviera.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withriviera.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withriviera.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withriviera.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://app.withriviera.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withriviera
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.withriviera.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Riviera's homepage pricing lists 'All channels + full API access' only on its Portfolio tier behind a 'Talk to us' call to action, and publishes no API documentation, llms.txt or contract (www.withriviera.com /docs, /api and /llms.txt all 404).
  evidence:
  - status: 200
    url: https://www.withriviera.com/
  - status: 404
    url: https://www.withriviera.com/docs
  - status: 404
    url: https://www.withriviera.com/llms.txt
  - status: 200
    url: https://app.withriviera.com/login
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Riviera (Riviera Inc., San Francisco, Y Combinator) builds AI voice and messaging agents for hotels that answer guest calls, SMS/iMessage, email and chat in many languages around the clock, handle dining orders, reservations and requests such as late check-out, and transfer to staff with an AI summary and full transcript. Hotels load policies, menus and FAQs into a knowledge base, design agent workflows in a visual editor, monitor calls live and review AI insights. API access is offered only on the sales-led Portfolio tier and no public API documentation is published.
image: https://www.withriviera.com/riviera.svg
layout: provider
modified: '2026-12-23'
name: Riviera
nav: Providers
network: true
overview: 'Riviera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, AI Agents, and Voice AI.


  Riviera''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Riviera Plans Pricing
  plan_count: 3
  slug: riviera-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riviera Domain Security
  slug: riviera-domain-security
  summary_line: TLSv1.3 · HSTS
slug: riviera
tags:
- Company
- Hospitality
- Hotels
- AI Agents
- Voice AI
- Conversational AI
- Guest Messaging
website: https://www.withriviera.com
---
