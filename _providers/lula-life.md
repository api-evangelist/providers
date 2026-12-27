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
- description: Partner API for integrating with Lula's property maintenance platform.
  name: Lula Partner API
  slug: lula-partner-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lula-life/llms/lula-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lula-life-llms.txt
- group: auth
  href: https://artifacts.apis.io/lula-life/well-known/lula-life-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lula-life-help-security.txt
- group: agent
  href: https://artifacts.apis.io/lula-life/well-known/lula-life-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lula-life-well-known.yml
- group: other
  href: https://artifacts.apis.io/lula-life/hosts/lula-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lula-life-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lula.life/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.lula.life/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lula.life/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://lula.life/login
- group: start
  title: ''
  type: GettingStarted
  url: https://lula.life/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.lula.life/
- group: auth
  href: https://artifacts.apis.io/lula-life/security/lula-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lula-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lula.life/
- group: company
  title: ''
  type: Blog
  url: https://lula.life/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://lula.life/flat-rate-maintenance-price
- group: commercial
  href: https://artifacts.apis.io/lula-life/terms/lula-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lula-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lula-life/privacy/lula-life-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lula-life-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lula-life/eligibility/lula-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lula-life-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lula-life/ai-preferences/lula-life-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lula-life-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lula-life/data-license/lula-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lula-life-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Partner API page provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://lula.life/partner-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Lula provides end-to-end residential property maintenance for property managers, offering a vetted network of over 9,000 professionals, flat‑rate pricing, and coordinated work order management across more than 350,000 properties in 50+ U.S. markets. Their platform integrates with major property management systems and delivers real‑time job tracking, AI‑driven intake, and quality assurance, aiming to simplify maintenance operations for landlords and managers.
image: https://lula.life/wp-content/uploads/2025/09/lula_og.jpg
layout: provider
modified: '2026-10-28'
name: Lula (maintenance)
nav: Providers
network: true
overview: 'Lula (maintenance) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Maintenance, and Real Estate.


  Lula (maintenance)''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lula-life/lula-life-2026-11-03T135115.png
security:
- kind: domain-security
  name: Lula (maintenance) Domain Security
  slug: lula-life-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: lula-life
tags:
- Company
- Property Management
- Maintenance
- Real Estate
website: https://lula.life/
---
