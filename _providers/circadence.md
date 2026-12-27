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
- description: Circadence provides AI‑powered cyber range and cyber readiness solutions.
  name: Circadence API
  slug: circadence-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/circadence/hosts/circadence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circadence-hosts.yml
- group: other
  href: https://artifacts.apis.io/circadence/vendors/circadence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circadence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/circadence/security/circadence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circadence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circadence.com/
- group: operate
  title: ''
  type: Support
  url: https://circadence.com/support-center/
- group: company
  title: ''
  type: Blog
  url: https://circadence.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/circadence
- group: start
  title: ''
  type: SignUp
  url: https://circadence.com/schedule-a-conversation/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://circadence.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circadence.com/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/circadence/workspace
- group: commercial
  href: https://artifacts.apis.io/circadence/terms/circadence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/circadence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/circadence/eligibility/circadence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/circadence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/circadence/ai-preferences/circadence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/circadence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/circadence/data-license/circadence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/circadence-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://circadence.com/
  - status: 403
    url: https://forgeglobal.com/circadence_stock/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Circadence provides AI‑powered cyber range and cyber readiness solutions. Their platform combines generative AI, high‑fidelity simulation, and immersive workforce development to train, test, and prepare cyber operations at enterprise and national scale. Products include RangeGPT, Range Conductor, Project Ares, and Security Immersion Workshops, serving private, public, and government sectors.
layout: provider
modified: '2026-10-08'
name: Circadence
nav: Providers
network: true
overview: 'Circadence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cybersecurity, Cyber Range, and Training.


  Circadence''s developer surface includes support, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/circadence/circadence-2026-11-03T124202.png
security:
- kind: domain-security
  name: Circadence Domain Security
  slug: circadence-domain-security
  summary_line: TLSv1.3 · DMARC
slug: circadence
tags:
- Company
- Artificial Intelligence
- Cybersecurity
- Cyber Range
- Training
website: https://circadence.com/
---
