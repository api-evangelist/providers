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
api_count: 1
apis:
- description: Bootify provides a code generation tool for Spring Boot applications. Documentation is available at the provided docs pages.
  name: Bootify API
  slug: bootify-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bootify-io/plans/bootify-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bootify-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bootify-io/hosts/bootify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bootify-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bootify.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bootify.io/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://bootify.io/docs/
- group: auth
  href: https://artifacts.apis.io/bootify-io/security/bootify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bootify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bootify.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://bootify.io/pricing.html
- group: start
  title: ''
  type: GettingStarted
  url: https://bootify.io/quickstart.html
- group: other
  title: ''
  type: Image
  url: https://bootify.io/img/logo-bootify-io.webp
- group: commercial
  href: https://artifacts.apis.io/bootify-io/terms/bootify-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bootify-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bootify-io/privacy/bootify-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bootify-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bootify-io/eligibility/bootify-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bootify-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bootify-io/ai-preferences/bootify-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bootify-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bootify-io/data-license/bootify-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bootify-io-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are served as HTML shells requiring JavaScript rendering, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://bootify.io/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: 'bootify-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://bootify.io/img/home/spring-boot-entity-creation.png
layout: provider
modified: '2026-11-02'
name: Bootify
nav: Providers
network: true
overview: 'Bootify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spring Boot, Code Generation, API Generation, Database Design, and Frontend Integration.


  Bootify''s developer surface includes documentation, pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: Bootify Plans Pricing
  plan_count: 3
  slug: bootify-io-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bootify Domain Security
  slug: bootify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bootify-io
tags:
- Spring Boot
- Code Generation
- API Generation
- Database Design
- Frontend Integration
website: https://bootify.io/
---
