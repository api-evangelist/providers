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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Travolp, an AI‑powered travel companion.
  name: Travolp API
  slug: travolp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/travolp-com/llms/travolp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travolp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/travolp-com/well-known/travolp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/travolp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/travolp-com/hosts/travolp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travolp-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://travolp.com/en-US/plans
- group: start
  title: ''
  type: Login
  url: https://travolp.com/en-US/sign-in
- group: auth
  href: https://artifacts.apis.io/travolp-com/security/travolp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travolp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travolp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://travolp.com/en-US/
- group: operate
  title: ''
  type: Support
  url: https://travolp.com/en-US/contact
- group: company
  title: ''
  type: Blog
  url: https://travolp.com/en-US/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travolp.com/en-US/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travolp.com/en-US/legal/privacy
created: '2026-11-26'
description: Travolp is an AI-powered travel companion and trip planner app that creates day‑by‑day itineraries, offers real‑time guidance, and includes features like travel eSIM, multilingual support, and agency white‑label plans. It helps users plan trips by simply describing destination preferences, then generates detailed routes, timings, and points of interest, updating on the fly as conditions change.
image: https://travolp.com/en-US/opengraph-image?505de99c3f47b379
layout: provider
modified: '2026-11-26'
name: Travolp
nav: Providers
network: true
overview: 'Travolp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Itinerary, Planner, and Multilingual.


  Travolp''s developer surface includes pricing, documentation, support, engineering blog, and 8 more developer resources.'
plans:
- name: Travolp Plans Pricing
  plan_count: 0
  slug: travolp-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.85
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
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
  name: Travolp Domain Security
  slug: travolp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: travolp-com
tags:
- Travel
- Artificial Intelligence
- Itinerary
- Planner
- Multilingual
website: https://travolp.com/
---
