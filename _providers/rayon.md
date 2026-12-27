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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rayon/plans/rayon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rayon-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://rayon.design
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rayon.design/documentation/rayon-documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rayon.design/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rayon.design/documentation/rayons-basics/start-here.md
- group: commercial
  title: ''
  type: Pricing
  url: https://rayon.design/pricing
- group: company
  title: ''
  type: Blog
  url: https://rayon.design/blog
- group: operate
  title: ''
  type: Support
  url: https://community.rayon.design/
- group: start
  title: ''
  type: SignUp
  url: https://rayon.design/app/auth/signup
- group: start
  title: ''
  type: Login
  url: https://rayon.design/app/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rayon.design/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rayon.design/privacy
- group: agent
  href: https://artifacts.apis.io/rayon/llms/rayon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rayon-llms.txt
- group: auth
  href: https://artifacts.apis.io/rayon/security/rayon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rayon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rayon/terms/rayon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rayon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rayon/privacy/rayon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rayon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rayon/eligibility/rayon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rayon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rayon/ai-preferences/rayon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rayon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rayon/data-license/rayon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rayon-data-license.yml
created: '2026-07-17'
description: Rayon is an AI-powered CAD (computer-aided design) platform built for interior designers and architects, positioned as a modern, browser-based alternative to legacy tools like AutoCAD and SketchUp. It provides professional 2D drafting and BIM-like tools (walls, zones, openings), real-time collaborative editing, annotation and dimensioning, layers and styles, parametric and library blocks, schedule/table generation, and DWG/DXF/PDF/image import and export. AI features cover asset generation, visualization, and image tracing, and teams can publish shared libraries and templates and present projects to clients. Rayon is a venture-backed company (Northzone, Seedcamp) delivered as a hosted web application; as of this enrichment pass it publishes no public developer API, SDK, webhook, or plugin surface — the product is end-user software with documentation, an academy, and a community forum.
image: https://www.rayon.design/opengraph-image.png
layout: provider
modified: '2026-07-20'
name: Rayon
nav: Providers
network: true
overview: 'Rayon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, CAD, and Architecture.


  Rayon''s developer surface includes documentation, getting-started guide, pricing, engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Rayon Plans Pricing
  plan_count: 3
  slug: rayon-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 27.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rayon/rayon-2026-09-02T152930.png
security:
- kind: domain-security
  name: Rayon Domain Security
  slug: rayon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rayon
tags:
- Company
- Enterprise
- Artificial Intelligence
- CAD
- Architecture
- Design
- BIM
- Interior Design
- Collaboration
website: https://rayon.design
---
