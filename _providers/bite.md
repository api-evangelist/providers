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
- description: Bite provides AI‑native trade compliance APIs as described on their developer portal.
  name: Bite API
  slug: bite-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bite/plans/bite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bite/changelog/bite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bite-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bite/llms/bite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bite-llms.txt
- group: other
  href: https://artifacts.apis.io/bite/hosts/bite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bite-hosts.yml
- group: other
  href: https://artifacts.apis.io/bite/vendors/bite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bite-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bitedata.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://bitedata.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://bitedata.io/wiki/getting-started
- group: auth
  href: https://artifacts.apis.io/bite/security/bite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitedata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bitedata.io/resources
- group: company
  title: ''
  type: Blog
  url: https://bitedata.io/blog
- group: operate
  title: ''
  type: Support
  url: https://bitedata.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://bitedata.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitedata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitedata.io/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.bitedata.io
- group: commercial
  href: https://artifacts.apis.io/bite/terms/bite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bite/privacy/bite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bite/eligibility/bite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bite/ai-preferences/bite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bite/data-license/bite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bite-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Developer portal requires login via Keycloak, returning only an HTML login page.
  evidence:
  - status: 200
    url: https://app.bitedata.io/openapi.json
  reason: partner-login
  state: gated
created: '2026-09-28'
description: Bite provides AI‑native trade compliance and HTS classification software that automates tariff lookups, screening, and post‑entry audits. It integrates with ERP, EDI, and supplier systems to monitor, analyze, and manage risk across the global trade lifecycle, offering scalable plans from single checks to enterprise workflows.
image: https://bitedata.io/og-default.jpg
layout: provider
modified: '2026-09-28'
name: Bite
nav: Providers
network: true
overview: 'Bite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trade, Compliance, Artificial Intelligence, Software-as-a-Service, and HTS.


  Bite''s developer surface includes changelog, getting-started guide, documentation, engineering blog, support, pricing, and 16 more developer resources.'
plans:
- name: Bite Plans Pricing
  plan_count: 4
  slug: bite-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 27.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 26.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bite/bite-2026-10-11T102415.png
security:
- kind: domain-security
  name: Bite Domain Security
  slug: bite-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bite
tags:
- Trade
- Compliance
- Artificial Intelligence
- Software-as-a-Service
- HTS
website: https://bitedata.io/
---
