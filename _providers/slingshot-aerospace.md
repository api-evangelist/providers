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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified developer entry point for Slingshot's orbital intelligence APIs — GSN Data (near-real-time observations, state vectors, tracking metrics from the Global Sensor Network and SSOT), Seradata (sat
  name: Slingshot Developer Suite
  slug: slingshot-developer-suite
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slingshot.space/product-portal
- group: commercial
  href: https://artifacts.apis.io/slingshot-aerospace/plans/slingshot-aerospace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slingshot-aerospace-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.slingshot.space/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/slingshot-aerospace/security/slingshot-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slingshot-aerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slingshot.space/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.slingshot.space/developersuite/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.slingshot.space/product-developer-docs
- group: start
  title: ''
  type: SignUp
  url: https://portal.slingshot.space/
- group: operate
  title: ''
  type: Support
  url: https://www.slingshot.space/faq
- group: company
  title: ''
  type: Blog
  url: https://www.slingshot.space/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slingshot-aerospace-inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slingshot.space/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slingshot.space/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/slingshot-aerospace/terms/slingshot-aerospace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slingshot-aerospace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slingshot-aerospace/privacy/slingshot-aerospace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slingshot-aerospace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slingshot-aerospace/eligibility/slingshot-aerospace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slingshot-aerospace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/slingshot-aerospace/ai-preferences/slingshot-aerospace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/slingshot-aerospace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/slingshot-aerospace/data-license/slingshot-aerospace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slingshot-aerospace-data-license.yml
created: '2026-07-17'
description: Slingshot Aerospace is a space operations intelligence and autonomy (SOIA) company that turns sensing, data fusion, and simulation into operational action for satellite operators, defense, and civil space agencies. Its Portal platform and Developer Suite expose orbital intelligence through APIs — the GSN Data API for near-real-time observations, state vectors, and tracking metrics from the Global Sensor Network and Sovereign Space Object Tracking (SSOT); the Seradata API for global satellite and launch intelligence, mission metadata, reliability history, and operator context; and a forthcoming MCP Insights Server exposing analytics, fusion results, and AI-derived insights from the Agatha AI and TALOS AI pipelines. API access is managed through the Portal with API-key credentials and RBAC, and usage is metered in Slingshot Processing Units (SPUs).
image: https://cdn.prod.website-files.com/6553609efc7ebb8aa8712fd7/65c2a9186e04fe56e2d9263b_Slingshot_Aerospace_OG.png
layout: provider
modified: '2026-10-06'
name: Slingshot Aerospace
nav: Providers
network: true
overview: 'Slingshot Aerospace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Space Situational Awareness, and Satellite Tracking.


  Slingshot Aerospace''s developer surface includes pricing, documentation, signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: Slingshot Aerospace Plans Pricing
  plan_count: 13
  slug: slingshot-aerospace-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.8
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
screenshot: https://apis.io/screenshots/slingshot-aerospace/slingshot-aerospace-2026-09-02T155849.png
security:
- kind: domain-security
  name: Slingshot Aerospace Domain Security
  slug: slingshot-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: slingshot-aerospace
tags:
- Company
- Space
- Aerospace
- Space Situational Awareness
- Satellite Tracking
- Orbital Intelligence
- Space Domain Awareness
- Defense
- Artificial Intelligence
- Data
website: https://www.slingshot.space/
---
