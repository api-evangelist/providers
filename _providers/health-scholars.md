---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://upskillai.com/
- group: company
  title: ''
  type: About
  url: https://upskillai.com/about/
- group: operate
  title: ''
  type: Support
  url: https://upskillai.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.upskillai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upskillai.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upskillai.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HealthScholars
- group: auth
  href: https://artifacts.apis.io/health-scholars/security/health-scholars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-scholars-domain-security.yml
- group: build
  href: https://artifacts.apis.io/health-scholars/packages/health-scholars-packages.yml
  title: ''
  type: Packages
  url: packages/health-scholars-packages.yml
- group: commercial
  href: https://artifacts.apis.io/health-scholars/plans/health-scholars-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/health-scholars-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/health-scholars/rate-limits/health-scholars-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/health-scholars-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/health-scholars/llms/health-scholars-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/health-scholars-llms.txt
- group: commercial
  href: https://artifacts.apis.io/health-scholars/terms/health-scholars-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/health-scholars-terms-of-service.yml
coverage:
  checked: '2026-08-22'
  detail: Health Scholars rebranded to UpSkillAI and sells XR training as an end-user product only — healthscholars.com 301s to upskillai.com, whose entire published site is 12 marketing pages with no developer section, and whose application backend api.upskillai.com answers unauthenticated callers with a bare 13-byte "404 Not Found".
  evidence:
  - status: 301
    url: https://healthscholars.com/
  - status: 200
    url: https://upskillai.com/
  - status: 404
    url: https://api.upskillai.com/openapi.json
  - status: 403
    url: https://api.healthscholars.com/openapi.json
  - status: 404
    url: https://upskillai.com/.well-known/agent-card.json
  - status: 404
    url: https://upskillai.com/pricing/
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'Health Scholars — which rebranded to UpSkillAI in 2025 and now trades at upskillai.com — builds AI-powered extended reality (XR/VR) simulation training for mission-critical, hands-on work in healthcare, emergency medical services, stroke assessment and defense. The platform pairs voice-driven VR simulations with simulation management and readiness reporting, letting hospital systems, first responders and government programs run standardized protocol training on headsets without instructors or extra equipment. Customers reach it through a hosted web console at app.upskillai.com. The company publishes no public developer program: there is no developer portal, API reference, OpenAPI or other machine-readable contract, SDK, webhook catalog or public pricing. The production backend behind its own application (api.upskillai.com, with the legacy AWS API Gateway host api.healthscholars.com) is private and rejects unauthenticated requests.'
image: https://upskillai.com/wp-content/uploads/2025/10/Health_Scholars_Logo_alt.svg
layout: provider
modified: '2026-08-22'
name: Health Scholars
nav: Providers
network: true
overview: 'Health Scholars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Training, Simulation, Virtual Reality, and Extended Reality.


  Health Scholars'' developer surface includes support and 12 more developer resources.'
plans:
- name: Health Scholars Plans Pricing
  plan_count: 0
  slug: health-scholars-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Health Scholars Rate Limits
  slug: health-scholars-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-scholars/health-scholars-2026-09-02T145711.png
security:
- kind: domain-security
  name: Health Scholars Domain Security
  slug: health-scholars-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: health-scholars
tags:
- Company
- Training
- Simulation
- Virtual Reality
- Extended Reality
- Healthcare
- Education
- Defense
- Emergency Medical Services
- Artificial Intelligence
website: https://upskillai.com/
---
