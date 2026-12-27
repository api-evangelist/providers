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
- description: Provides programmatic access to Docket Alarm case data, pricing plans, and documentation.
  name: Developer API
  slug: developer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/docket-alarm/plans/docket-alarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docket-alarm-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/docket-alarm/well-known/docket-alarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docket-alarm-well-known.yml
- group: other
  href: https://artifacts.apis.io/docket-alarm/hosts/docket-alarm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docket-alarm-hosts.yml
- group: build
  href: https://artifacts.apis.io/docket-alarm/packages/docket-alarm-packages.yml
  title: ''
  type: SDKs
  url: packages/docket-alarm-packages.yml
- group: build
  href: https://artifacts.apis.io/docket-alarm/packages/docket-alarm-packages.yml
  title: ''
  type: Packages
  url: packages/docket-alarm-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docketalarm.com/TermsOfService
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docketalarm.com/Privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sandbox.docketalarm.com/news
- group: start
  title: ''
  type: Login
  url: https://www.docketalarm.com/login/google
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocketAlarm
- group: auth
  href: https://artifacts.apis.io/docket-alarm/security/docket-alarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docket-alarm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docketalarm.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.docketalarm.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.docketalarm.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.docketalarm.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docketalarm.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.docketalarm.com/blog
- group: commercial
  href: https://artifacts.apis.io/docket-alarm/terms/docket-alarm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docket-alarm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docket-alarm/privacy/docket-alarm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docket-alarm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docket-alarm/eligibility/docket-alarm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docket-alarm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docket-alarm/ai-preferences/docket-alarm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docket-alarm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docket-alarm/data-license/docket-alarm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docket-alarm-data-license.yml
created: '2026-10-14'
description: Docket Alarm provides a cloud‑based platform that aggregates and delivers federal, state, and intellectual‑property court filings. Attorneys and paralegals can search, receive alerts, and run analytics on litigation outcomes. The service offers a public Developer API for programmatic access to case data, pricing plans, and documentation, supporting legal research and workflow automation.
image: https://www.docketalarm.com/site_media/img/logo75px.png
layout: provider
modified: '2026-10-14'
name: Docket Alarm
nav: Providers
network: true
overview: 'Docket Alarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Litigation, and Data.


  Docket Alarm''s developer surface includes documentation, API reference, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Docket Alarm Plans Pricing
  plan_count: 4
  slug: docket-alarm-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 27.1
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
screenshot: https://apis.io/screenshots/docket-alarm/docket-alarm-2026-11-03T130833.png
security:
- kind: domain-security
  name: Docket Alarm Domain Security
  slug: docket-alarm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: docket-alarm
tags:
- Company
- Legal Tech
- Litigation
- Data
website: https://www.docketalarm.com
---
