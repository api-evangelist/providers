---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/genflik-com/plans/genflik-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genflik-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/genflik-com/llms/genflik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genflik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/genflik-com/well-known/genflik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genflik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/genflik-com/hosts/genflik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genflik-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genflik.com/terms
- group: operate
  title: ''
  type: Support
  url: https://genflik.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genflik.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://genflik.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://genflik.com/press
- group: auth
  href: https://artifacts.apis.io/genflik-com/security/genflik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genflik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genflik.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but provide no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 0
    url: https://api.genflik.com/openapi.json
  - status: 200
    url: https://genflik.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: GenFlik provides an AI-powered user‑generated content video creation platform that lets marketers produce professional video ads in minutes. It offers realistic talking avatars, voice cloning, auto‑subtitles, and supports 31 languages, enabling rapid creation of viral marketing videos without filming. The service integrates with Shopify and other e‑commerce platforms, focusing on ease of use and AI‑driven content generation.
image: https://genflik.com/opengraph.jpg?v=2
layout: provider
modified: '2026-11-09'
name: GenFlik
nav: Providers
network: true
overview: 'GenFlik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Marketing, UGC, and Shopify.


  GenFlik''s developer surface includes support, pricing, and 9 more developer resources.'
plans:
- name: GenFlik Plans Pricing
  plan_count: 1
  slug: genflik-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/genflik-com/genflik-com-2026-12-08T211647.png
security:
- kind: domain-security
  name: GenFlik Domain Security
  slug: genflik-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genflik-com
tags:
- Artificial Intelligence
- Video
- Marketing
- UGC
- Shopify
website: https://genflik.com/
---
