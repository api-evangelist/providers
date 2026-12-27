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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI drawing in your browser, sketch on the canvas and get a finished picture that keeps your lines, turn a photo into a drawing, or print coloring pages.
  name: Aidrawing API
  slug: aidrawing-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aidrawing-app/plans/aidrawing-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aidrawing-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aidrawing-app/llms/aidrawing-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidrawing-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/aidrawing-app/well-known/aidrawing-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidrawing-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/aidrawing-app/hosts/aidrawing-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aidrawing-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidrawing-app/vendors/aidrawing-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aidrawing-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://aidrawing.app/sign-up
- group: auth
  href: https://artifacts.apis.io/aidrawing-app/security/aidrawing-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidrawing-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidrawing.app
- group: docs
  title: ''
  type: Documentation
  url: https://aidrawing.app/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aidrawing.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aidrawing.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aidrawing.app/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://aidrawing.app/support
- group: start
  title: ''
  type: GettingStarted
  url: https://aidrawing.app/sketch-to-image
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aidrawing.app/mcp
  - status: 200
    url: https://aidrawing.app
  reason: partner-login
  state: gated
created: '2026-12-23'
description: AIDrawing.app provides an AI drawing service that converts user‑uploaded sketches, photos, or text descriptions into finished images, including watercolor, ink, and other styles. It also generates printable black‑and‑white coloring pages from user input. The service is offered via a credit‑based model and subscription plans for batch processing.
image: https://aidrawing.app/og.jpg
layout: provider
modified: '2026-12-23'
name: aidrawing.app
nav: Providers
network: true
overview: 'aidrawing.app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drawing, Image Generation, and Sketch.


  aidrawing.app''s developer surface includes signup flow, documentation, pricing, support, getting-started guide, and 9 more developer resources.'
plans:
- name: aidrawing.app Plans Pricing
  plan_count: 6
  slug: aidrawing-app-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: aidrawing.app Domain Security
  slug: aidrawing-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aidrawing-app
tags:
- Company
- Artificial Intelligence
- Drawing
- Image Generation
- Sketch
- Web App
website: https://aidrawing.app
---
