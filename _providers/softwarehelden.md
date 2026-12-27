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
api_count: 1
apis:
- description: API for Softwarehelden platform (details behind login)
  name: Softwarehelden API
  slug: softwarehelden-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/softwarehelden/hosts/softwarehelden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/softwarehelden-hosts.yml
- group: other
  href: https://artifacts.apis.io/softwarehelden/vendors/softwarehelden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/softwarehelden-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.softwarehelden.com/
- group: auth
  href: https://artifacts.apis.io/softwarehelden/security/softwarehelden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwarehelden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://softwarehelden.com/
- group: company
  title: ''
  type: Blog
  url: https://www.softwarehelden.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.softwarehelden.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.softwarehelden.com/impressum
- group: commercial
  href: https://artifacts.apis.io/softwarehelden/terms/softwarehelden-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/softwarehelden-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/softwarehelden/privacy/softwarehelden-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/softwarehelden-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/softwarehelden/eligibility/softwarehelden-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/softwarehelden-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/softwarehelden/ai-preferences/softwarehelden-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/softwarehelden-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/softwarehelden/data-license/softwarehelden-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/softwarehelden-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: Developer portal requires login and renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://portal.softwarehelden.com/Login?ReturnUrl=%2F
  reason: partner-login
  state: gated
created: '2026-10-18'
description: Softwarehelden is a German digital transformation and AI software company offering the Cluu platform, which connects complex IT landscapes into a unified digital environment. It enables businesses to modernize processes, integrate AI, and improve efficiency without replacing existing systems. Services include products, solutions, consulting, and support for enterprises navigating digitalization challenges, with a focus on automotive testing, data management, and AI-driven automation.
layout: provider
modified: '2026-10-18'
name: Softwarehelden
nav: Providers
network: true
overview: 'Softwarehelden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Transformation, Automation, and Automotive Testing.


  Softwarehelden''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/softwarehelden/softwarehelden-2026-11-03T143504.png
security:
- kind: domain-security
  name: Softwarehelden Domain Security
  slug: softwarehelden-domain-security
  summary_line: TLSv1.3 · HSTS
slug: softwarehelden
tags:
- Company
- Artificial Intelligence
- Digital Transformation
- Automation
- Automotive Testing
website: https://softwarehelden.com/
---
