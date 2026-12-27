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
api_count: 1
apis:
- description: Provides AI image-to-SVG conversion via REST endpoints. Documentation links are /api-docs and /settings/apikeys.
  name: Unlimited SVG API
  slug: unlimited-svg-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/unlimited-svg/plans/unlimited-svg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unlimited-svg-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unlimited-svg/llms/unlimited-svg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlimited-svg-llms.txt
- group: other
  href: https://artifacts.apis.io/unlimited-svg/hosts/unlimited-svg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unlimited-svg-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlimited-svg/vendors/unlimited-svg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unlimited-svg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unlimited-svg.run/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlimited-svg.run/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://unlimited-svg.run/pricing
- group: company
  title: ''
  type: Blog
  url: https://unlimited-svg.run/blog
- group: auth
  href: https://artifacts.apis.io/unlimited-svg/security/unlimited-svg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlimited-svg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unlimited-svg.run
coverage:
  checked: '2026-12-14'
  detail: Homepage redirects to a JS landing page; API docs pages return HTML shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://unlimitedsvg.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Unlimited-SVG offers an AI‑powered service that converts raster images (PNG, JPG, WebP) into clean, editable SVG vectors. The tool is available as an online converter and as a REST API for designers, product teams, and developers who need to rebuild logos, UI mockups, illustrations, or technical drawings. Users can preview a watermarked SVG for free and pay $0.99 per unlocked file, or subscribe for higher conversion limits and API access.
image: https://unlimited-svg.run/og-cover.png
layout: provider
modified: '2026-12-14'
name: Unlimited-SVG
nav: Providers
network: true
overview: 'Unlimited-SVG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include vector conversion, Design Tools, REST API, image tracing, and Graphic Design.


  Unlimited-SVG''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Unlimited-SVG Plans Pricing
  plan_count: 4
  slug: unlimited-svg-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unlimited-SVG Domain Security
  slug: unlimited-svg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unlimited-svg
tags:
- vector conversion
- Design Tools
- REST API
- image tracing
- Graphic Design
- CAD
website: https://unlimited-svg.run
---
