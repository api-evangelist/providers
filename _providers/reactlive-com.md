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
- description: Live event transcription, translation, and summarisation API
  name: ReactLive API
  slug: reactlive-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reactlive-com/plans/reactlive-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reactlive-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reactlive-com/llms/reactlive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reactlive-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reactlive-com/well-known/reactlive-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reactlive-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reactlive-com/hosts/reactlive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reactlive-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reactlive.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.reactlive.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reactlive.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reactlive.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.reactlive.com/docs/wall
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.reactlive.com/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.reactlive.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reactlive.com/setup
- group: auth
  href: https://artifacts.apis.io/reactlive-com/security/reactlive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactlive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reactlive.com/
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.reactlive.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: ReactLive provides AI‑powered live event transcription, translation, and summarisation. It captures every audience question, generates real‑time captions in 50+ languages, and delivers a full report shortly after the session, enabling seamless audience engagement and post‑event insights.
image: https://cdn.reactlive.com/resources/website/reactlive/images/og.png
layout: provider
modified: '2026-11-22'
name: ReactLive
nav: Providers
network: true
overview: 'ReactLive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Live Events, Transcription, and Translation.


  ReactLive''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: ReactLive Plans Pricing
  plan_count: 6
  slug: reactlive-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 24.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReactLive Domain Security
  slug: reactlive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reactlive-com
tags:
- Company
- Artificial Intelligence
- Live Events
- Transcription
- Translation
- Summarisation
website: https://reactlive.com/
---
