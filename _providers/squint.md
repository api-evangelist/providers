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
  href: https://artifacts.apis.io/squint/security/squint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squint.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.squint.ai
- group: company
  title: ''
  type: Blog
  url: https://www.squint.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.squint.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.squint.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.squint.ai/terms
- group: commercial
  href: https://artifacts.apis.io/squint/terms/squint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/squint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/squint/privacy/squint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/squint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/squint/eligibility/squint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/squint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/squint/ai-preferences/squint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/squint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/squint/data-license/squint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/squint-data-license.yml
created: '2026-07-17'
description: Squint is a Manufacturing Intelligence platform that uses AI and augmented reality to help industrial and frontline operations teams lower downtime and improve quality at scale. Its mobile app captures and digitizes tribal knowledge from video and real work, orchestrates workflows and work assignments across employees and locations, provides AI-powered troubleshooting and expert guidance, and delivers analytics on performance across teams and sites. Founded by Devin Bhushan, Squint began in manufacturing and serves automotive, food and beverage, oil and gas, heavy industrials, equipment, consumer packaged goods, and energy customers, expanding into healthcare and hospitality. Backed by Menlo Ventures. As of this enrichment pass Squint exposes no public developer API; its documentation and application are gated behind a Squint workspace login.
image: https://cdn.prod.website-files.com/650d89844a661d79c18d6d47/698e278a895cd8ac4b5a8425_(x2).png
layout: provider
modified: '2026-07-21'
name: Squint
nav: Providers
network: true
overview: 'Squint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing Intelligence, Industrial AI, Frontline Operations, and Augmented Reality.


  Squint''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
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
screenshot: https://apis.io/screenshots/squint/squint-2026-09-02T160645.png
security:
- kind: domain-security
  name: Squint Domain Security
  slug: squint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: squint
tags:
- Company
- Manufacturing Intelligence
- Industrial AI
- Frontline Operations
- Augmented Reality
- Knowledge Management
- Workflow Automation
website: https://squint.ai
---
