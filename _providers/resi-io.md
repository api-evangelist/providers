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
- group: commercial
  href: https://artifacts.apis.io/resi-io/plans/resi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resi-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/resi-io/well-known/resi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/resi-io/hosts/resi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/resi-io/vendors/resi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resi-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://resi.io/privacy-policy-tiktok/
- group: company
  title: ''
  type: Newsroom
  url: http://resi.io/press/
- group: auth
  href: https://artifacts.apis.io/resi-io/security/resi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resi.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://resi.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://resi.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://resi.io/contact/
- group: build
  title: ''
  type: Integration
  url: https://resi.io/integrations/
coverage:
  checked: '2026-11-16'
  detail: API documentation at https://api.resi.io/docs serves a Swagger UI HTML page without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.resi.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Resi provides live streaming and video solutions for various industries, offering hardware encoders, software streaming platforms, and AI‑enhanced studio tools. Their services include multi‑site streaming, on‑demand video, and real‑time analytics, targeting churches, education, athletics, government, events, and corporate customers. Resi emphasizes low‑latency, resilient streaming protocols and customizable integrations to deliver high‑quality broadcast experiences.
image: https://resi.io/wp-content/uploads/2026/10/OG-Social-Image.jpg
layout: provider
modified: '2026-11-16'
name: Resi
nav: Providers
network: true
overview: 'Resi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Video, Live, and Encoding.


  Resi''s developer surface includes pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: Resi Plans Pricing
  plan_count: 11
  slug: resi-io-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resi Domain Security
  slug: resi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resi-io
tags:
- Company
- Streaming
- Video
- Live
- Encoding
website: https://resi.io/
---
