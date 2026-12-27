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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/glowforge/security/glowforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glowforge-domain-security.yml
- group: design
  href: https://artifacts.apis.io/glowforge/lifecycle/glowforge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glowforge-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.glowforge.com/
- group: company
  title: ''
  type: Website
  url: https://glowforge.com
- group: operate
  title: ''
  type: Support
  url: https://support.glowforge.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.glowforge.com
- group: company
  title: ''
  type: Blog
  url: https://glowforge.com/blog/main
- group: commercial
  title: ''
  type: Pricing
  url: https://glowforge.com/m/payment-options
- group: start
  title: ''
  type: SignUp
  url: https://accounts.glowforge.com/users/sign_in
- group: start
  title: ''
  type: Login
  url: https://accounts.glowforge.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glowforge.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glowforge.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glowforge
- group: commercial
  href: https://artifacts.apis.io/glowforge/terms/glowforge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glowforge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glowforge/privacy/glowforge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glowforge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glowforge/eligibility/glowforge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glowforge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glowforge/ai-preferences/glowforge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glowforge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glowforge/data-license/glowforge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glowforge-data-license.yml
created: '2026-07-17'
description: 'Glowforge is a Seattle-based consumer hardware company that makes desktop 3D laser printers (Glowforge Pro, Plus, Aura, and Spark) which cut and engrave materials such as wood, acrylic, leather, fabric, and paper. The machines are cloud-connected: designs are prepared in the browser-based Glowforge App (app.glowforge.com) and sent to the printer over the internet, with camera-based material placement, autofocus, and an online design catalog and marketplace. Glowforge does not publish a public developer API; its developer-facing footprint is limited to open-source GPL firmware and kernel components on GitHub (published for license compliance) and a public system status page.'
image: https://cdn.builder.io/api/v1/image/assets%2F69fac0673d2644f0a0a962e1cb3045ef%2F482977e3ddd44d169668d3e7397148fd
layout: provider
modified: '2026-07-19'
name: Glowforge
nav: Providers
network: true
overview: 'Glowforge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Laser Cutting, 3D Printing, and Manufacturing.


  Glowforge''s developer surface includes support, engineering blog, pricing, signup flow, and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glowforge/glowforge-2026-07-25T215931.png
security:
- kind: domain-security
  name: Glowforge Domain Security
  slug: glowforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glowforge
tags:
- Company
- Hardware
- Laser Cutting
- 3D Printing
- Manufacturing
- Maker
- Consumer Electronics
- IoT
website: https://glowforge.com
---
